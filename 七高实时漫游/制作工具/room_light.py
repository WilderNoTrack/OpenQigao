"""Ambient light transport templates for repeated rooms. Runs once when authoring.
Channel R measures nearby occlusion from the horizontal and upward hemispheres.
Channel G measures visibility to diffuse daylight across the window opening.
The camera samples the finished volume in furniture space; all 825 rooms share it.
"""
from scene_common import *
from scipy.ndimage import gaussian_filter as blur, maximum_filter
from time import perf_counter
import numba as nb
import struct
W,D,H=160,192,80
@nb.njit(cache=True)
def deposit(A,tris):
 for i in range(len(tris)):
  a,b,c=tris[i]
  u,v,w=b-a
  dx,dy,dz=c-a
  m=max(1,math.ceil(1.73*max(abs(u),abs(v),abs(w),abs(dx),abs(dy),abs(dz))))
  for j in range(m+1):
   for k in range(m-j+1):
    x=math.floor(a[0]+(j*u+k*dx)/m)
    y=math.floor(a[1]+(j*v+k*dy)/m)
    z=math.floor(a[2]+(j*w+k*dz)/m)
    if 0<=x<W and 0<=y<D and 0<=z<H:A[z,y,x]=1.
@nb.njit(parallel=True,fastmath=True,cache=True)
def trace(A,steps,windows,study):
 F=np.zeros_like(A);L=F.copy()
 # Sub-voxel projected area is pre-integrated into the medium. Use jittered rays, then denoise.
 for z in nb.prange(H):
  for y in range(D):
   for x in range(W):
    total=0.
    for d in range(len(steps)):
     weight=1.
     for j in range(len(steps[d])):
      i=x+steps[d,j,0];k=y+steps[d,j,1];h=z+steps[d,j,2]
      if i<0 or i>=W or k<0 or k>=D or h<0 or h>=H:break
      t=A[h,k,i]
      blocked=weight*t
      total+=blocked*(1-j/len(steps[d]))
      weight-=blocked
      if weight<.04:break
    F[z,y,x]=1-total/len(steps)
    lum=0.
    for p in range(len(windows)):
     u=windows[p,0]-x;v=windows[p,1]-y;w=windows[p,2]-z
     span=math.sqrt(u*u+v*v+w*w)+.0001
     fac=abs(u if study else v)/span
     # Windows illuminate nearby surfaces more strongly. The tail approximates diffuse interreflection.
     n=1+int(span*.64)
     gain=1.
     for j in range(1,n,1):
      i=int(x+.5+j*u/n);k=int(y+.5+j*v/n);h=int(z+.5+j*w/n)
      if 0<=i<W and 0<=k<D and 0<=h<H:
       gain*=1.-min(.968,1.19*A[h,k,i])
       if gain<.08:break
     lum+=gain*(.42+.58*fac)/(1.+(span/73.)**2)
    L[z,y,x]=lum/len(windows)
 return F,L
def bake(study):
 if study:
  start=np.float32([-4.2,-4.8,-.122]);dim=np.float32([8.4,9.6,4.08])
  match=('教室结构｜','室内陈设｜教室','室内近景｜教室')
  targets=[(-3.828,y,z) for y in [-3.23,-1.09,1.18,3.27] for z in (1.424,2.936)]
 else:
  start=np.float32([-2.16,-3.71,-.111]);dim=np.float32([4.32,7.42,3.52])
  match=('寝室结构｜','室内陈设｜寝室','室内近景｜寝室','室内陈设｜床品·1')
  targets=[(x,3.415,z) for x in (-.784,-.27,.27,.784) for z in (1.396,2.434)]
 scale=np.float32([W,D,H])/dim
 A=np.zeros((H,D,W),np.float32)
 for key,m in meshes.items():
  if not key.startswith(match):continue
  mask=np.array([palette[c]['kind'] not in ('clear','lamp') for c in m['materials']])[m['m']]
  f=m['f'][mask];ind=np.vstack([f[:,:3],f[f[:,3]>=0][:,[0,2,3]]])
  deposit(A,(m['v'][ind]-start)*scale)
 # Soft virtual envelope behind the window and the closed portions of the facade.
 if study:
  A[:22,:,6]=1;A[71:,:,6]=1;A[:,:,4]=.145
 else:
  A[:24,-7,:]=1;A[:,:,-11:][:,-7,:]=1;A[:, -7,:11]=1
 A=blur(A,.51)
 dens=np.minimum(A*1.02,.95)
 directions=[]
 for i in range(27):
  az=i*2.399963;z=-.66+1.65*((i+.5)/27.)
  h=math.sqrt(1.-z*z)
  directions.append([h*math.cos(az),h*math.sin(az),z])
 # 0.82 m travel, biased to fine geometry.
 steps=np.int32(np.rint(np.array(directions)[:,None,:]*scale*np.linspace(.052,.858,16)[None,:,None]))
 F,L=trace(dens,steps,(np.float32(targets)-start)*scale,study)
 V=np.clip(np.stack([blur(F,.709),blur(L,1.887)],axis=-1),0.,1.)
 print('study' if study else 'dorm',V.mean(axis=(0,1,2)),flush=True)
 return np.uint8(np.round(V*255))
if __name__=='__main__':
 t=perf_counter()
 with (temp/'room_light.dat').open('wb') as f:
  f.write(struct.pack('<III',W,D,H*2))
  for study in (True,False):f.write(bake(study).tobytes())
 print('baked interiors in',round(perf_counter()-t,2),'s')
