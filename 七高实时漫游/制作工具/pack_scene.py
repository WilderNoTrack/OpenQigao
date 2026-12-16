"""Pack a Godot-specific geometry stream from the same validated database as the Blender file.
Material bytes are sRGB R/G/B, surface ID, roughness, metallic. No external textures are required.
"""
from scene_common import *
import struct
import export as exporter
# Material ID table is mirrored in campus.gdshader.
ids="solid brick paver roof rib stone glassbrick parquet cement stucco wood bark turf rubber soil rock fabric asphalt glass curtain lamp leaf bush water clear skylight shopglass milky roompane".split()
def props(k,s):
    kind=k if k in ('shopglass','milky','roompane') else (s['kind'] or 'solid')
    surf=1 if kind in ('clear','skylight','shopglass','milky','roompane') else 2 if kind=='water' else 0
    return dict(s,category=surf,col=s['col']+bytes([ids.index(kind),round(s['rough']*255),round(s['metal']*255)]).hex())
spec={k:props(k,s) for k,s in palette.items()}
exporter.mat_class=lambda s:s['category']
def brief(text):
    a=encode(text);file.write(struct.pack('<I',len(a)));file.write(a)
def room_code(key):
    if key.startswith(('教室结构｜','室内陈设｜教室','室内近景｜教室','室内点缀｜课堂')):return 64
    if key.startswith(('寝室结构｜','室内陈设｜寝室','室内近景｜寝室','室内陈设｜床品','室内点缀｜寝室')):return 128
    return 0
def localize(v,n,attr,inds):
    # Pair the two halves of a quad after welding. Preserve the first-use order of
    # the original faces, then store nearby vertices contiguously. No simplification.
    # Glass keeps the original order for back-to-front blending.
    tri=inds.reshape(-1,3)
    start=np.full(len(v),len(tri),dtype=np.int32)
    np.minimum.at(start,tri[:,0],np.arange(len(tri),dtype=np.int32))
    tri=tri[np.argsort(start[tri[:,0]],kind='stable')]
    flat=tri.ravel()
    rank=np.full(len(v),len(flat),dtype=np.int32)
    np.minimum.at(rank,flat,np.arange(len(flat),dtype=np.int32))
    perm=np.argsort(rank,kind='stable')
    inv=np.empty(len(v),dtype=np.int32)
    inv[perm]=np.arange(len(v),dtype=np.int32)
    assert np.array_equal(perm[inv[flat]],flat)
    return v[perm],n[perm],attr[perm],inv[flat]
def geom(distance=36):
    keys=list(dict.fromkeys(o[2] for o in objects))
    count=collections.Counter()
    brief(keys)
    for i,key in enumerate(keys):
        arrays=list(exporter.assemble(meshes[key],spec))
        file.write(struct.pack('<I',len(arrays)))
        for kind,v,n,attr,inds in arrays:
            if not kind and len(inds)>12:v,n,attr,inds=localize(v,n,attr,inds)
            count.update(vertices=len(v),triangles=len(inds)//3,surfaces=1)
            file.write(struct.pack('<III',kind,len(v),len(inds)))
            file.write(to_godot(v).tobytes())
            file.write(to_godot(n).tobytes())
            if not kind and room_code(key):
                attr=attr.copy()
                attr[:,3]+=room_code(key)
            file.write(attr[:,:4].tobytes())
            file.write((attr[:,4:].astype('<f4')/255).tobytes())
            file.write(inds.reshape(-1,3)[:,[0,2,1]].astype('<i4').tobytes())
        if i%50==0: print(i,key,count,flush=True)
    print('geometry',len(keys),count,flush=True)
    # Use a common centre for both foliage levels so their visibility cannot diverge.
    low={(g,n,p,a,s):k for g,n,k,p,a,s,l in objects if l=='web'}
    clusters=collections.defaultdict(list)
    for g,n,k,p,a,s,l in objects:
        if l=='web':continue
        hi=low[(g,n,p,a,s)] if l=='blender' else ''
        step=23 if hi else distance
        group=('25 教室与寝室·动态陈设',k,hi,0,0) if detail_key(k) else (g,k,hi,math.floor(p[0]/step),math.floor(p[1]/step))
        clusters[group].append([*to_godot(p).tolist(),math.radians(a),s[0],s[2],s[1]])
    brief([[g,k,h,values] for (g,k,h,_,_),values in clusters.items()])
    print('instance batches',len(clusters),'lod pairs',sum(bool(g[2]) for g in clusters),flush=True)
def collisions():
    shapes=collections.defaultdict(list)
    for g,name,k,w,nat,alpha in world_tris(collision=True):
        # Keep physical thresholds, rails, curbs and steps, skip leaf geometry and tiny ornament.
        a,b,c=w[:,0],w[:,1],w[:,2]
        n=np.cross(b-a,c-a)
        twice=np.linalg.norm(n,axis=1)
        dim=w.max(axis=1)-w.min(axis=1)
        keep=~nat & ((twice>.013)|((dim.max(axis=1)>.25)&(twice>.003))|((dim[:,1]>.10)&(twice>.005)))
        if g.startswith(('15','16','23')):keep &= (dim[:,1]>.4)&(w.min(axis=1)[:,1]<3.)
        # Double sided collisions; horizontal surfaces should present the up normal.
        t=w[keep]
        if len(t):
            flip=n[keep,1]>0
            t[flip]=t[flip][:,[0,2,1]]
            shapes[g].append(t)
    brief(list(shapes))
    total=0
    for g,arr in shapes.items():
        T=np.concatenate(arr)
        file.write(struct.pack('<I',len(T)))
        file.write(T.astype('<f4').tobytes())
        total+=len(T)
    print('physics triangles',total,flush=True)
def info():
    spots=[]
    for i,cam in enumerate(db['cameras'],1):
        c=dict(cam);pos=to_godot(c['pos']);target=to_godot(c['target'])
        d=target-pos
        if 'quaternion' in c:
            w,x,y,z=c['quaternion']
            d=to_godot([-2*(x*z+w*y),-2*(y*z-w*x),2*(x*x+y*y)-1])
        view=d/np.linalg.norm(d)
        if c.get('ortho'):
            pos=np.array([-150,455,-61],np.float32)
            view=np.array([0,-1,-.001],np.float32)
        spots.append([c['name'],pos.tolist(),view.tolist(),float(c['lens']),float(c['shift']),bool(c.get('ortho'))])
    routes=json.loads((src/'viewer'/'routes.json').read_text(encoding='utf-8'))
    for r in routes:
        r['points']=np.round(to_godot(r['points']).astype(np.float64),5).tolist()
    lamps=[]
    for label,p,w,size,col,direction in db['lights']:
        lamps.append([to_godot(p).tolist(),round(w,3),round(size,3),col,label,to_godot(direction).tolist()])
    dump(project/'data'/'tour.json',dict(spots=spots,walks=routes,lamps=lamps))
    room_index=json.loads((temp.parent/'build'/'rooms.json').read_text('utf8'))
    for key in room_index:
        for f in ['center','walk','door']:key[f]=np.round(to_godot(key[f]).astype(np.float64),5).tolist()
    dump(project/'data'/'rooms.json',room_index)
    print('tour',len(spots),len(routes),len(lamps))
if __name__=='__main__':
    with (temp/'campus.dat').open('wb') as file:
        geom()
        collisions()
        info()
