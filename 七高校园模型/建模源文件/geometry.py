"""Campus geometry kit. Coordinates are metres. X east, Y north, Z upwards.
A local front faces -Y. Positive angles rotate counter-clockwise from above.
"""
from math import *
from contextlib import contextmanager
from pathlib import Path
import random, numpy as np, pickle, json, sys, time, os, re
from collections import Counter,defaultdict
from functools import lru_cache
import shapely as sh
from shapely.geometry import Polygon,MultiPolygon,LineString,Point,box as rect
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

root=Path(__file__).resolve().parent.parent
build=root.parent/'工作区'/'build'
build.mkdir(exist_ok=True,parents=True)
rng=random.Random(7721)
palette={}
meshes={}
objects=[]
cameras=[]
lights=[]
def area_light(x,y,z,energy,size,color=(1.,.964,.88),direction=(0,0,-1),label='室内照明'):
 p=coord(x,y,z);dr=sub(coord(x+direction[0],y+direction[1],z+direction[2]),p)
 lights.append((label,p,energy,size,color,dr))
log=[]
categories={}
zone='00 场地'
cur=None
frame=(1,0,0,0,0)
def group(name):
 global zone
 zone=name;categories[name]=len(categories)
def material(key,col,rough=.65,metal=0.,kind='',**props):
 palette[key]=dict(col=col,rough=rough,metal=metal,kind=kind,**props)
 return key
def cam(label,eye,aim,lens=38,shift=0,ortho=None):
 cameras.append(dict(name=label,pos=eye,target=aim,lens=lens,shift=shift,ortho=ortho))
def lerp(a,b,t):return a+(b-a)*t
def points(a,b,n):return [lerp(a,b,i/(n-1)) for i in range(n)] if n>1 else [(a+b)*.5]
def centers(a,b,n):return [lerp(a,b,(i+.5)/n) for i in range(n)]
def off(p,d):return tuple(a+b for a,b in zip(p,d))
def sub(p,d):return tuple(a-b for a,b in zip(p,d))
def mult(p,k):return tuple(a*k for a in p)
def norm(p):return sqrt(sum(a*a for a in p))
def unit(p):return mult(p,1/max(1.e-12,norm(p)))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def mix3(p,q,t):return tuple(lerp(a,b,t) for a,b in zip(p,q))
def coord(x=0,y=0,z=0):
 c,s,a,b,h=frame
 return (c*x-s*y+a,s*x+c*y+b,h+z)
@contextmanager
def at(x=0,y=0,z=0,deg=0):
 global frame
 old=frame
 c,s=frame[:2];C,S=cos(radians(deg)),sin(radians(deg))
 frame=(c*C-s*S,s*C+c*S,*coord(x,y,z))
 try:yield
 finally:frame=old
class Buffer:
 def __init__(self):
  self.v=[];self.f=[];self.m=[];self.ids={};self.smooth=[]
 def add(self,mat,verts,faces,sm=False):
  if mat is None:return
  i=len(self.v)
  if frame==(1,0,0,0,0):self.v.extend(verts)
  else:
   c,s,x,y,z=frame;self.v.extend((c*a-s*b+x,s*a+c*b+y,d+z) for a,b,d in verts)
  fs=self.f
  for f in faces:
   if len(f)==3:fs.append((i+f[0],i+f[1],i+f[2],-1))
   elif len(f)==4:fs.append((i+f[0],i+f[1],i+f[2],i+f[3]))
   else:raise ValueError(f)
  self.m.extend([self.ids.setdefault(mat,len(self.ids))]*len(faces));self.smooth.extend([sm]*len(faces))
 def finish(self):
  for k in self.ids:
   if k not in palette:raise KeyError('unknown material '+k)
  v=np.array(self.v,np.float32);f=np.array(self.f,np.int32);m=np.array(self.m,np.int16);sm=np.array(self.smooth,bool)
  assert np.isfinite(v).all() and f.max()<len(v)
  return dict(v=v,f=f,m=m,materials=list(self.ids),smooth=sm)
@contextmanager
def mesh(name,x=0,y=0,z=0,deg=0,*,asset=False,lod='all',area=None):
 """A single editable object. Repeated assets can be placed with put()."""
 global cur,frame
 old=cur,frame
 n_lights=len(lights)
 cur=Buffer();frame=(1,0,0,0,0)
 try:yield cur
 except:raise
 else:
  if cur.f:
   base=name;k=0
   while name in meshes:
    if asset:raise ValueError('existing asset '+base)
    k+=1;name=base+'·'+str(k)
   meshes[name]=cur.finish()
   if not asset:
    frame=old[1]
    with at(x,y,z,deg):
     for i in range(n_lights,len(lights)):
      label,powerpos,en,sz,col,dr=lights[i]
      lights[i]=(label,coord(*powerpos),en,sz,col,sub(coord(*dr),coord()))
    put(name,x,y,z,deg,lod=lod,area=area)
 finally:cur,frame=old
def put(key,x=0,y=0,z=0,deg=0,scale=1,*,name=None,lod='all',area=None):
 if key not in meshes:raise KeyError(key)
 if isinstance(scale,(float,int)):scale=(scale,)*3
 rot=deg+degrees(atan2(frame[1],frame[0]))
 objects.append((area or zone,name or key,key,coord(x,y,z),rot,scale,lod))
def face(mat,*vs,smooth=False):
 cur.add(mat,vs,[tuple(range(len(vs)))],smooth)
def quad(mat,a,b,c,d):cur.add(mat,(a,b,c,d),[(0,1,2,3)])
def tri(mat,a,b,c):cur.add(mat,(a,b,c),[(0,1,2)])
boxfaces=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def wall(mat,x0,y0,z0,x1,y1,z1):
 if x1<x0:x0,x1=x1,x0
 if y1<y0:y0,y1=y1,y0
 if z1<z0:z0,z1=z1,z0
 if x1-x0<.0001 or y1-y0<.0001 or z1-z0<.0001:return
 cur.add(mat,[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],boxfaces)
def box(mat,x,y,z,w,d,h):
 wall(mat,x-w*.5,y-d*.5,z-h*.5,x+w*.5,y+d*.5,z+h*.5)
def base(mat,x,y,z,w,d,h):
 wall(mat,x-w*.5,y-d*.5,z,x+w*.5,y+d*.5,z+h)
def slab(mat,x0,y0,x1,y1,z):
 quad(mat,(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z))
def panel(mat,x0,x1,y,z0,z1):
 quad(mat,(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1))
def beam(mat,a,b,w,h=None):
 if h is None:h=w
 d=sub(b,a)
 if norm(d)<1e-6:return
 p=unit(cross((0,0,1) if abs(d[0])+abs(d[1])>1e-5 else (0,1,0),d))
 q=unit(cross(d,p))
 offs=[off(mult(p,u*w/2),mult(q,v*h/2)) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 cur.add(mat,[off(k,o) for k in (a,b) for o in offs],boxfaces)
@lru_cache(None)
def circle_n(n):
 return [(cos(i*tau/n),sin(i*tau/n)) for i in range(n)]
@lru_cache(None)
def ring_faces(n):
 return [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
@lru_cache(None)
def end_faces(n):
 return [(0,i+1,i) for i in range(1,n-1)]+[(n,n+i,n+i+1) for i in range(1,n-1)]
def rod(mat,a,b,r,r2=None,n=8,cap=True,smooth=False):
 if r2 is None:r2=r
 d=sub(b,a)
 if norm(d)<.0001:return
 if abs(d[0])+abs(d[1])<1.e-8:
  vs=[(pt[0]+rad*x,pt[1]+rad*y,pt[2]) for pt,rad in ((a,r),(b,r2)) for x,y in circle_n(n)]
  if d[2]<0:vs=vs[n:]+vs[:n]
 else:
  p=unit(cross((0,0,1),d));q=unit(cross(d,p))
  vecs=[(p[0]*x+q[0]*y,p[1]*x+q[1]*y,p[2]*x+q[2]*y) for x,y in circle_n(n)]
  vs=[(pt[0]+rad*x,pt[1]+rad*y,pt[2]+rad*z) for pt,rad in ((a,r),(b,r2)) for x,y,z in vecs]
 cur.add(mat,vs,ring_faces(n)+end_faces(n) if cap else ring_faces(n),smooth)
def cyl(mat,x,y,z,r,h,n=12,top=None,sm=False):
 rod(mat,(x,y,z),(x,y,z+h),r,top,n,True,sm)
def path3(mat,pts,r,n=6,close=False):
 for a,b in zip(pts,pts[1:]+(pts[:1] if close else [])):rod(mat,a,b,r,n=n,cap=False)
def beamline(mat,pts,w,h,close=False):
 for a,b in zip(pts,pts[1:]+(pts[:1] if close else [])):beam(mat,a,b,w,h)
def sheet(mat,pts,w,z,close=False):
 if len(pts)<2:return
 nv=[];sz=len(pts)
 for i,(x,y) in enumerate(pts):
  prev=pts[(i-1)%sz] if i>0 or close else pts[0]
  nxt=pts[(i+1)%sz] if i<sz-1 or close else pts[-1]
  un=unit((nxt[0]-prev[0],nxt[1]-prev[1]))
  a,b=un[1]*w*.5,-un[0]*w*.5
  nv.extend(((x+a,y+b,z),(x-a,y-b,z)))
 cur.add(mat,nv,[(i,(i+2)%(sz*2),(i+3)%(sz*2),i+1) for i in range(0,(sz if close else sz-1)*2,2)])
def arc(cx,cy,r,a=0,b=360,n=40,sy=1):
 return [(cx+r*cos(t),cy+r*sin(t)*sy) for t in points(radians(a),radians(b),n+1)]
def marking(mat,cx,cy,r,z,w=.08,n=48,a=0,b=360):sheet(mat,arc(cx,cy,r,a,b,n),w,z)
def sphere(mat,x,y,z,rx,ry=None,rz=None,n=9,l=5,sm=True,jitter=0,rnd=rng):
 if ry==None:ry=rx
 if rz==None:rz=rx
 coords=[(x,y,z-rz)]
 fs=[]
 for j in range(1,l):
  a=pi*(j/l-.5)
  for u,v in circle_n(n):
   f=1+(rnd.uniform(-jitter,jitter) if jitter else 0)
   coords.append((x+rx*cos(a)*u*f,y+ry*cos(a)*v*f,z+rz*sin(a)*f))
  if j>1:
   m=(j-2)*n+1
   fs.extend([(u+m,v+m,p+m,q+m) for u,v,p,q in ring_faces(n)])
 k=len(coords);coords.append((x,y,z+rz))
 for i in range(n):fs.extend(((0,(i+1)%n+1,i+1),(k,k-n+i,k-n+(i+1)%n)))
 cur.add(mat,coords,fs,sm)
def poly(mat,shape,z,depth=0,edge=None):
 if not hasattr(shape,'geom_type'):shape=Polygon(shape)
 if shape.is_empty:return
 if shape.geom_type!='Polygon':
  if hasattr(shape,'geoms'):
   for p in shape.geoms:poly(mat,p,z,depth,edge)
  return
 if not shape.is_valid:shape=shape.buffer(0)
 if shape.is_empty or shape.area<.000001:return
 if shape.geom_type!='Polygon':return poly(mat,shape,z,depth,edge)
 shape=orient(shape)
 tris=sh.constrained_delaunay_triangles(shape)
 pts={};fc=[]
 def idx(u,v,h):return pts.setdefault((u,v,h),len(pts))
 for triangle in tris.geoms:
  a,b,c=list(triangle.exterior.coords)[:3]
  if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])<0:b,c=c,b
  fc.append(tuple(idx(u,v,z) for u,v in (a,b,c)))
  if depth:fc.append(tuple(idx(u,v,z-depth) for u,v in (c,b,a)))
 if depth:
  for ring in [shape.exterior,*shape.interiors]:
   coords=list(ring.coords)
   for a,b in zip(coords,coords[1:]):
    if not edge:fc.append((idx(*a,z-depth),idx(*b,z-depth),idx(*b,z),idx(*a,z)))
    else:quad(edge,(*a,z-depth),(*b,z-depth),(*b,z),(*a,z))
 cur.add(mat,list(pts),fc)
def profile(mat,shape,y,d):
 # XZ face towards the front, extruded backwards.
 if not hasattr(shape,'geom_type'):shape=Polygon(shape)
 if shape.is_empty:return
 if shape.geom_type!='Polygon':
  if hasattr(shape,'geoms'):
   for p in shape.geoms:profile(mat,p,y,d)
  return
 if not shape.is_valid:return profile(mat,shape.buffer(0),y,d)
 shape=orient(shape);pts={};fs=[]
 def index(u,v,t):return pts.setdefault((u,t,v),len(pts))
 for t in sh.constrained_delaunay_triangles(shape).geoms:
  a,b,c=list(t.exterior.coords)[:3]
  if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])<0:b,c=c,b
  fs.append(tuple(index(*k,y) for k in (a,b,c)))
  if d:fs.append(tuple(index(*k,y+d) for k in (c,b,a)))
 if d:
  for ring in [shape.exterior,*shape.interiors]:
   coords=list(ring.coords)
   for a,b in zip(coords,coords[1:]):
    fs.append((index(*a,y+d),index(*b,y+d),index(*b,y),index(*a,y)))
 cur.add(mat,list(pts),fs)
def ribbon(mat,points,width,z,depth=0,cap='flat'):
 poly(mat,LineString(points).buffer(width*.5,quad_segs=5,cap_style=cap),z,depth)
def rounded(x,y,w,d,r=.6,n=5):
 return rect(x-w/2+r,y-d/2+r,x+w/2-r,y+d/2-r).buffer(r,quad_segs=n)
def spline(anchors,n=7,closed=False):
 src=[np.array(k) for k in anchors]
 p=([src[-1]]+src+src[:2]) if closed else ([src[0]]+src+[src[-1]])
 out=[]
 for a,b,c,d in zip(p,p[1:],p[2:],p[3:]):
  for i in range(n):
   t=i/n
   out.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*(t*t)+(-a+3*b-3*c+d)*(t*t*t))))
 return out+[tuple(src[0] if closed else src[-1])]
def finish(name='campus'):
 print('meshes',len(meshes),'placements',len(objects),'unique polys',sum(len(d['f']) for d in meshes.values()))
 print('faces with instances', {lod:sum(len(meshes[key]['f']) for area,n,key,pos,rot,sc,l in objects if l in ('all',lod)) for lod in ['blender','web']})
 obj=dict(meshes=meshes,objects=objects,palette=palette,cameras=cameras,lights=lights,log=log)
 with (build/(name+'.pkl')).open('wb') as f:pickle.dump(obj,f,protocol=5)
 (build/'cameras.json').write_text(json.dumps(cameras,ensure_ascii=False,indent=2),'utf-8')
 print(Counter(x[0] for x in objects))
