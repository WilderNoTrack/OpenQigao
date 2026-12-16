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
def world_tris(omit_detail=False):
    cached={}
    for g,name,key,origin,angle,scale,lod in objects:
        if lod=='blender' or key.startswith('商品柜'):continue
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
