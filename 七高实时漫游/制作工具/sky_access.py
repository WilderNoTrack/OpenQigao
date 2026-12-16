"""Bake directional sky transmission in world space. Voxel light data works for both foliage LODs.
Ambient occlusion is camera independent, with SSAO and dynamic directional shadows layered in game.
"""
from scene_common import *
import numba as nb
from scipy.ndimage import gaussian_filter as blur, zoom
from time import perf_counter
import struct
W,D,H=768,640,64
STEP=.625
origin=(-388,-2.5,-265)
t=perf_counter()
@nb.njit(cache=True)
def deposit(d,faces,weight):
    # Stratified barycentric integration by triangle area.
    for n in range(len(weight)):
        x,y,z=faces[n,0]
        u,v,w=faces[n,1]-faces[n,0]
        p,q,r=faces[n,2]-faces[n,0]
        area=.5*math.sqrt((v*r-w*q)**2+(w*p-u*r)**2+(u*q-v*p)**2)
        if area<.0005 or weight[n]<=0:continue
        if max(y,y+v,y+q)<4.15:continue
        m=min(1400,1+int(max(abs(u),abs(v),abs(w),abs(p),abs(q),abs(r))*2.8))
        da=weight[n]*area/(m*(m+1)*.5)
        for j in range(m):
            a=(j+.34)/m
            for k in range(m-j):
                b=(k+.34)/m
                i=int(x+u*a+p*b);h=int(y+v*a+q*b);l=int(z+w*a+r*b)
                if i>=0 and i<W and h>=4 and h<H and l>=0 and l<D:
                    d[h,l,i]+=da

@nb.njit(parallel=True,cache=True,fastmath=True)
def integrate(T,dirs):
    # Integrate a deterministic cosine hemisphere by sweeps. In the absence of surfaces
    # visibility tends back toward sky light, approximating the contribution of bounces.
    grid=np.ones((len(dirs),D,W),np.float32)
    tmp=np.ones_like(grid)
    sky=np.zeros_like(T)
    for h in range(H-1,-1,-1):
        for n in nb.prange(len(dirs)):
            fx,fz=dirs[n]
            ix=int(math.floor(fx));iz=int(math.floor(fz));ux=fx-ix;uz=fz-iz
            fall=math.exp(-STEP*math.sqrt(1+fx*fx+fz*fz)/18.)
            for z in range(4,D-4):
                a=z+iz
                for x in range(4,W-4):
                    b=x+ix
                    e=(grid[n,a,b]*(1-ux)+grid[n,a,b+1]*ux)*(1-uz)+(grid[n,a+1,b]*(1-ux)+grid[n,a+1,b+1]*ux)*uz
                    tmp[n,z,x]=(1.-(1.-e)*fall)*T[h,z,x]
        grid,tmp=tmp,grid
        for z in nb.prange(D):
            for n in range(len(dirs)):
                for x in range(W):
                    sky[h,z,x]+=grid[n,z,x]/len(dirs)
    return sky

density=np.zeros((H,D,W),np.float32)
for g,name,k,tr,nat,alpha in world_tris():
    tr=(tr-np.float32(origin))/np.float32(STEP)
    w=np.where(nat,.118,np.where(alpha,.19,1.55)).astype('f4')
    deposit(density,tr,w)
print('coverage',density.mean(),perf_counter()-t,flush=True)
# A small prefilter removes cracks between adjacent walls. Protect the open ground layer.
trans=np.exp(-np.minimum(5.5,blur(np.minimum(density,3.5),.40)))
dirs=[]
for i in range(28):
    u=math.sqrt((i+.25)/28.)
    r=min(2.9,u/math.sqrt(1.-u*u))
    dirs.append((math.cos(i*2.399963)*r,math.sin(i*2.399963)*r))
sky=integrate(trans,np.float32(dirs))
print('integrated',sky.mean(),perf_counter()-t,flush=True)
sky=blur(sky,(.68,.78,.78),mode='nearest')
contact=1-.66*blur(1-trans,.87)-.34*blur(1-trans,2.08)
volume=np.clip(np.stack([sky,contact],axis=-1)*255+.5,0,255).astype('u1')
with (temp/'bake.dat').open('wb') as f:
    f.write(struct.pack('<III',W,D,H));f.write(volume.tobytes())
    # Periodic noise atlas. Only one fetch per octave, stable at distance with mipmaps.
    rng=np.random.default_rng(6817)
    def pattern(fr):
        a=rng.standard_normal((fr,fr),dtype=np.float32)
        return zoom(a,1024/fr,order=3,mode='grid-wrap',grid_mode=True)
    n=np.stack([sum(pattern(fr)*a for fr,a in ((8,.68),(16,.38),(32,.23),(64,.16),(128,.09),(256,.07))),
                pattern(64)*.5+pattern(128)*.42+pattern(256)*.35+pattern(512)*.24,
                rng.standard_normal((1024,1024)),pattern(12)*.88+pattern(53)*.26],axis=-1)
    n=n/(n.std(axis=(0,1))+.00001)
    f.write(np.clip(128+n*45,0,255).astype('u1').tobytes())
print('written',volume.nbytes,perf_counter()-t,flush=True)
