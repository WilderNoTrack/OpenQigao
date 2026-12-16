"""One metric transform for surfaces, the physics mesh and the sky visibility grid."""
from pathlib import Path
import pickle, math, json, collections, sys
import numpy as np
out=Path(__file__).resolve().parent.parent
src=out.parent/'七高校园模型'/'建模源文件'
temp=out.parent/'工作区'/'实时'
temp.mkdir(parents=True,exist_ok=True)
project=out/'Godot工程'
sys.path.insert(0,str(src))
db=pickle.loads((temp.parent/'build'/'campus.pkl').read_bytes())
objects=[o for o in db['objects'] if o[0][:2]!='21']
meshes=db['meshes'];palette=db['palette']
def to_godot(array):
    a=np.asarray(array,dtype='<f4')[...,[0,2,1]]
    a[...,2]*=-1
    return a
def detail_key(k):return k.startswith(('室内陈设｜','室内近景｜','室内点缀｜'))
def low_furniture(k):
    # Collision-only shapes preserve aisles and head clearance. No chair spindles, labels or pages.
    if not k.startswith('室内陈设｜'):return []
    if '教室' in k:
        return [(x,-.301,.006,1.29,5.092,.781) for x in (-2.4715,-.9985,.9985,2.4715)]
    if '寝室' in k:
        return [(x,.135,.012,1.038,4.418,1.98) for x in (-1.284,1.284)]
    return []
def interior_prisms(k):
    out=[]
    for x,y,z,w,d,h in low_furniture(k):
        p=np.array([[x+i*w/2,y+j*d/2,z+c*h] for c in (0,1) for j in (-1,1) for i in (-1,1)],np.float32)
        inds=np.array([[0,2,1],[2,3,1],[4,5,6],[6,5,7],[0,1,4],[4,1,5],[1,3,5],[5,3,7],[2,6,3],[3,6,7],[0,4,2],[2,4,6]])
        out.append(p[inds])
    return np.concatenate(out) if out else None
def world_tris(omit_detail=False,collision=False):
    cached={}
    for g,name,key,origin,angle,scale,lod in objects:
        if lod=='blender' or key.startswith('商品柜'):continue
        if detail_key(key):
            if collision and key.startswith('室内陈设｜'):
                if key not in cached:cached[key]=interior_prisms(key)
                tris=cached[key]
                if tris is not None:
                    r=math.radians(angle);c,s=math.cos(r),math.sin(r)
                    R=np.array([[c,s,0],[-s,c,0],[0,0,1]],np.float32)
                    w=to_godot((tris*np.array(scale,np.float32))@R+np.array(origin,np.float32))
                    nothing=np.zeros(len(w),dtype=bool)
                    yield g,name,key,w,nothing,nothing
            continue
        if key not in cached:
            m=meshes[key];fi=m['f'];q=fi[:,3]>=0
            ind=np.concatenate([fi[:,:3],fi[q][:,[0,2,3]]])
            kinds=[palette[mat]['kind'] for mat in m['materials']]
            ids=np.concatenate([m['m'],m['m'][q]])
            nat=np.isin(kinds,['leaf','bush','soil'])[ids]
            alpha=np.isin(kinds,['skylight','clear'])[ids]
            cached[key]=ind,nat,alpha,m['v']
        ind,nat,alpha,v=cached[key]
        r=math.radians(angle);c,s=math.cos(r),math.sin(r)
        R=np.array([[c,s,0],[-s,c,0],[0,0,1]],np.float32)
        world=(v*np.array(scale,np.float32))@R+np.array(origin,np.float32)
        w=to_godot(world)[ind]
        yield g,name,key,w,nat,alpha
def encode(o):
    return json.dumps(o,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode('utf8')
def dump(path,obj):path.write_bytes(encode(obj))
