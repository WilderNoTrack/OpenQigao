"""Export standalone glTF 2.0 and compact vertex-colour data for the local viewer.
No add-ons. All GLB meshes use metres, Y up under one conversion parent.
"""
from pathlib import Path
import gzip, pickle, sys, math, struct, json
from collections import defaultdict, Counter
import numpy as np
root=Path(__file__).resolve().parent.parent
build=root.parent/'工作区'/'build'
def dumps(x):return json.dumps(x,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode('utf-8')
def pad(b,space=b'\0'):return b+space*((-len(b))%4)
def pbr(name,r=.77,m=0,c=[1.,1.,1.,1.],**kwargs):
 return dict(name=name,doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=c,roughnessFactor=r,metallicFactor=m),**kwargs)
types=[pbr('砌体、石材与铺装'),pbr('金属与栏杆',.39,.59),pbr('窗玻璃与幕墙',.226,.327),
       pbr('透光天窗和玻璃门',.28,.168,[1,1,1,.49],alphaMode='BLEND'),pbr('水面',.23,.334),
       pbr('绿化',.92),pbr('发光面',.48,0,emissiveFactor=[.64,.592,.455]),pbr('红砖',.83),
       pbr('瓦片',.65),pbr('路面',.95)]
def mat_class(spec):
 return {'glass':2,'curtain':2,'clear':3,'skylight':3,'water':4,'leaf':5,'bush':5,'lamp':6,'brick':7,'roof':8,'paver':9}.get(spec['kind'],1 if spec['metal']>.16 else 0)
def unit(v):
 return v / np.maximum(1e-14,np.linalg.norm(v,axis=1,keepdims=True))
def assemble(buf,palette):
 # One face normal at each corner of flat-shaded faces. Average linked smooth ones only.
 p=buf['v'];f=buf['f'].copy();q=f[:,3]>=0
 f[~q,3]=f[~q,2]
 v=p[f]
 n1=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])
 n2=np.cross(v[:,2]-v[:,0],v[:,3]-v[:,0])
 n=unit(n1+n2)
 ok1=np.linalg.norm(n1,axis=1)>1.e-10
 ok2=np.linalg.norm(n2,axis=1)>1.e-10
 mask=(ok1 | ok2)&(np.linalg.norm(n,axis=1)>.999)
 smooth=buf['smooth']&mask
 normals=np.zeros_like(p)
 if np.any(smooth):
  for j in range(4):
   use=smooth if j<3 else smooth&q
   np.add.at(normals,f[use,j],n[use])
  normals=unit(normals)
 classes=np.array([mat_class(palette[k]) for k in buf['materials']],np.uint8)[buf['m']]
 colors=np.array([list(bytes.fromhex(palette[k]['col'])) for k in buf['materials']],np.uint8)[buf['m']]
 for category in np.unique(classes):
  use=np.flatnonzero((classes==category)&mask)
  if not len(use):continue
  count=3+q[use].astype(np.int32)
  fi=np.repeat(use,count);verts=f[use][np.arange(4)[None,:]<count[:,None]]
  ns=n[fi].copy()
  if np.any(smooth[use]):
   replace=smooth[fi]&(np.linalg.norm(normals[verts],axis=1)>.999)
   ns[replace]=normals[verts[replace]]
  start=count.cumsum(dtype=np.int32)-count
  # A minimal index buffer. Drop faces with no visible area, and use a single
  # triangle for a quad that converges to a point at one end.
  idx=np.vstack([start[ok1[use],None]+np.array([0,1,2],np.int32),
                 start[ok2[use],None]+np.array([0,2,3],np.int32)])
  # Remove duplicated corners along smooth surfaces and flat tessellated letterforms.
  if np.any(smooth[use]) or (q[use].mean()<.72 and len(fi)>800):
   params=np.column_stack([verts, np.rint(ns*4096).astype(np.int32),buf['m'][fi]]).astype('i4')
   _,uni,reverse=np.unique(params.view(np.dtype((np.void,params.shape[1]*4))).reshape(-1),return_index=True,return_inverse=True)
   verts=verts[uni];ns=ns[uni];fi=fi[uni];idx=reverse.reshape(-1)[idx]
  if not np.all(ok1[use]) or not np.all(ok2[use]==q[use]):
   u,rev=np.unique(idx.reshape(-1),return_inverse=True)
   verts=verts[u];ns=ns[u];fi=fi[u];idx=rev.reshape(-1,3)
  assert np.isfinite(ns).all() and np.allclose(np.linalg.norm(ns,axis=1),1.,atol=2e-5)
  yield int(category),p[verts],ns,colors[fi],idx.astype('<u2' if len(verts)<65535 else '<u4').reshape(-1)
class Scene:
 def __init__(self):
  self.body=bytearray()
  self.meta={'asset':{'version':'2.0','generator':'七高校园｜实景比例重建'} ,'scene':0,
    'scenes':[{'name':'成都七中高新校区','nodes':[0]}],
    'nodes':[{'name':'盛安街 666 号','rotation':[-math.sqrt(.5),0,0,math.sqrt(.5)],'children':[]}],
    'materials':types,'meshes':[],'bufferViews':[],'accessors':[],'cameras':[]}
  self.web=bytearray();self.batches=[];self.area={};self.stats=Counter()
 def node(self,n):
  i=len(self.meta['nodes']);self.meta['nodes'].append(n);return i
 def layer(self,g):
  if g not in self.area:
   self.area[g]=self.node(dict(name=g,children=[]))
   self.meta['nodes'][0]['children'].append(self.area[g])
  return self.meta['nodes'][self.area[g]]['children']
 def accessor(self,data,target=34962,norm=False,bounds=False):
  assert len(self.body)%4==0
  b=data.tobytes()
  view={'buffer':0,'byteOffset':len(self.body),'byteLength':len(b),'target':target}
  self.body+=pad(b)
  desc=dict(bufferView=len(self.meta['bufferViews']),componentType={'f':5126,'H':5123,'B':5121,'I':5125,'L':5125}[data.dtype.char],
            count=len(data),type=('VEC%d'%data.shape[1] if data.ndim==2 else 'SCALAR'))
  if norm:desc['normalized']=True
  if bounds:desc.update(min=data.min(axis=0).tolist(),max=data.max(axis=0).tolist())
  self.meta['bufferViews'].append(view);self.meta['accessors'].append(desc);return len(self.meta['accessors'])-1
 def as_web(self,pos,nor,srgb,idx,cl):
  # Uint8 sRGB and packed signed unit normals. A complete part has one draw call.
  ns=np.round(nor*127).astype('i1')
  start=len(self.web)
  for v in [pos,ns,srgb,idx]:self.web+=pad(v.tobytes())
  return [start,len(pos),len(idx),idx.itemsize,int(cl)]
 def write_mesh(self,key,buf,palette,instances):
  prim=[];tbl=[];id0=len(self.meta['meshes'])
  for category,p,n,color,idx in assemble(buf,palette):
   c=color.astype('f4')/255.
   c=np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4)
   linear=np.column_stack([np.rint(c*255).astype('u1'),np.full(len(c),255,'u1')])
   at=dict(POSITION=self.accessor(p,bounds=True),NORMAL=self.accessor(n),COLOR_0=self.accessor(linear,norm=True))
   i=self.accessor(idx,target=34963);prim.append(dict(attributes=at,indices=i,material=category,mode=4))
   tbl.append(self.as_web(p,n,color,idx,category))
   self.stats['uniqueTriangles']+=len(idx)//3;self.stats['triangles']+=len(instances)*len(idx)//3
   self.stats['vertices']+=len(p);self.stats['primitives']+=1
  if not prim:return
  self.meta['meshes'].append(dict(name=key,primitives=prim))
  groups=defaultdict(list)
  for g,name,pos,a,s in instances:
   if a:rot=[0.,0.,math.sin(math.radians(a*.5)),math.cos(math.radians(a*.5))]
   ob=dict(name=name,mesh=id0,translation=list(pos))
   if s!=(1,1,1):ob['scale']=list(s)
   if a:ob['rotation']=rot
   self.layer(g).append(self.node(ob))
   groups[g].append([*pos,math.radians(a),*s])
  for g,coords in groups.items():self.batches.append([int(g[:2]),key,tbl,coords])
 def add_camera(self,c):
  from scipy.spatial.transform import Rotation
  eye=np.array(c['pos']);tgt=np.array(c['target'])
  if 'quaternion' in c:
   a,b,d,e=c['quaternion'];q=[b,d,e,a]
  else:
   z=eye-tgt;z=z/np.linalg.norm(z)
   x=np.cross([0,0,1],z)
   if np.linalg.norm(x)<.00001:x=np.array([1.,0.,0.])
   else:x=x/np.linalg.norm(x)
   y=np.cross(z,x)
   q=Rotation.from_matrix(np.array([x,y,z]).T).as_quat().tolist()
  cq=q
  ratio=16/9 if 'quaternion' in c else 1.6
  if c.get('ortho'):
   desc=dict(type='orthographic',orthographic=dict(xmag=c['ortho']/2,ymag=c['ortho']/2/ratio,znear=.09,zfar=3500))
  else:
   # glTF's symmetric frustum has no lens shift. Make it centre on the same point.
   if c['shift']:
    theta=math.atan(c['shift']*36/c['lens'])
    rot_0=Rotation.from_quat(q)*Rotation.from_rotvec([theta,0,0])
    q=rot_0.as_quat().tolist()
   desc=dict(type='perspective',perspective=dict(aspectRatio=ratio,yfov=2*math.atan(18/c['lens']/ratio),znear=.09,zfar=3500))
  desc['name']=c['name'];camid=len(self.meta['cameras'])
  self.meta['cameras'].append(desc)
  self.layer('00 取景机位').append(self.node(dict(name=c['name'],translation=c['pos'],rotation=q,camera=camid)))
  c['q']=cq if c['shift'] else q
 def save(self,cameras):
  self.meta['buffers']=[{'byteLength':len(self.body)}]
  self.meta['nodes'][0]['children'].sort(key=lambda n:self.meta['nodes'][n]['name'])
  js=pad(dumps(self.meta),b' ')
  glb=root/'成都七中高新校区.glb'
  with glb.open('wb') as f:
   f.write(struct.pack('<4sIII4s',b'glTF',2,len(js)+len(self.body)+28,len(js),b'JSON'))
   f.write(js);f.write(struct.pack('<I4s',len(self.body),b'BIN\0'));f.write(self.body)
  tree={'b':self.batches,'c':cameras,'a':list(self.area),'s':dict(self.stats)}
  media=build/'viewer.gz'
  header=pad(dumps(tree),b' ')
  with gzip.GzipFile(str(media),'wb',compresslevel=5,mtime=0) as f:
   f.write(struct.pack('<I',len(header)));f.write(header);f.write(self.web)
  report=dict(self.stats,meshes=len(self.meta['meshes']),nodes=len(self.meta['nodes']),glbBytes=glb.stat().st_size,
              webBytes=media.stat().st_size,cameras=len(cameras))
  (build/'glb_stats.json').write_bytes(dumps(report))
  print('exported',report)
def main():
 with (build/'campus.pkl').open('rb') as f:
  db=pickle.load(f)
 scene=Scene()
 slots=defaultdict(list)
 for g,name,k,pos,angle,s,lod in db['objects']:
  if lod=='blender':continue
  slots[k].append((g,name,pos,angle,s))
 for k,ls in slots.items():scene.write_mesh(k,db['meshes'][k],db['palette'],ls)
 for c in db['cameras']:scene.add_camera(c)
 scene.save(db['cameras'])
if __name__=='__main__':main()
