"""Validate sampled walk surfaces, overhead clearance and route segments on the actual meshes.
Run after make.py. No collision engine or external geometry service is used.
"""
from pathlib import Path
import pickle,json,math,sys
from dataclasses import dataclass,field
from collections import defaultdict, Counter
from math import sin,cos,pi,radians
import numpy as np
from schoolstairs import Y0,Y1,RUN,CENTRE,N,LAND,CX
from residences import YY,GY,HZ,GX,GF,TOP,XWEST,XEAST,REDFACE,WUFACE
from gymnasium import FOY,F,WEST,X,Y
from shops import SUP,RECESS,RDOOR,WDOOR,wupath
import geometry
build=geometry.build
db=pickle.load(open(build/('academy.pkl' if '--academy' in sys.argv else 'campus.pkl'),'rb'))
def nparray(x):return np.asarray(x,dtype=np.float64)
def place(v,org,ang,scale=(1.,1.,1.)):
 a=radians(ang);R=nparray([[cos(a),sin(a),0],[-sin(a),cos(a),0],[0,0,1]])
 return nparray(v)*nparray(scale)@R+nparray(org)
def bounds(v):return np.stack([v.min(0),v.max(0)])
def overlapping(a,b):
 return (a[...,0,:]<=b[...,1,:]).all(-1)&(a[...,1,:]>=b[...,0,:]).all(-1)
class Scene:
 def __init__(self,mode='blender'):
  self.items=[];self.box=[]
  self.panes={}
  self.common={}
  self.files={}
  bounds_cache={}
  for group,name,key,origin,angle,scale,lod in db['objects']:
   if lod not in (mode,'all'):continue
   if group.startswith('21 '):continue
   if key not in bounds_cache:
    b=bounds(db['meshes'][key]['v'])
    bounds_cache[key]=np.array([[u,v,w] for u in b[:,0] for v in b[:,1] for w in b[:,2]])
   bb=bounds(place(bounds_cache[key],origin,angle,scale))
   self.box.append(bb);self.items.append((group,name,key,origin,angle,scale))
  self.box=np.array(self.box)
 def crop(self,bd):
  vs=[];idx=[];mats=[]
  for i in np.flatnonzero(overlapping(self.box,bd)):
   group,name,key,origin,angle,scale=self.items[i]
   record=self.panes.get(i)
   if record is None:
    # Proxy tests still use the full triangles. Cache frequently hit wings only.
    if key not in self.common:
     buf=db['meshes'][key];faces=buf['f'];m=buf['m']
     q=faces[:,3]>=0
     tr=np.concatenate((faces[:,:3],faces[q][:,[0,2,3]]),axis=0)
     self.common[key]=(buf['v'],tr,np.r_[m,m[q]])
    vv,tr,mm=self.common[key]
    vs0=place(vv,origin,angle,scale)[tr]
    lower=np.minimum(np.minimum(vs0[:,0],vs0[:,1]),vs0[:,2]).T.copy()
    upper=np.maximum(np.maximum(vs0[:,0],vs0[:,1]),vs0[:,2]).T.copy()
    record=vs0,mm,lower,upper
    if (key==name and len(tr)>400) or len(tr)>35000:self.panes[i]=record
   vs0,mm,lower,upper=record
   keep=(lower[0]<=bd[1,0])&(upper[0]>=bd[0,0])&(lower[1]<=bd[1,1])&(upper[1]>=bd[0,1])&(lower[2]<=bd[1,2])&(upper[2]>=bd[0,2])
   if keep.any():
    vs.append(vs0[keep]);idx.extend([i]*sum(keep));mats.extend(mm[keep])
  if not vs:return None
  return Samples(np.concatenate(vs),np.array(idx),np.array(mats),self.items)
class Samples:
 def __init__(self,T,I,M,items):
  self.tr=T;self.lo=T.min(1);self.hi=T.max(1);self.I=I;self.M=M;self.items=items
  self.O=T[:,0];self.A=T[:,1]-self.O;self.B=T[:,2]-self.O
  self.N=np.cross(self.A,self.B)
 def label(self,hit):
  g,n,k,_,_,_=self.items[self.I[hit]]
  return n+' / '+db['meshes'][k]['materials'][self.M[hit]]
 def ztest(self,point):
  x,y,z=point;e=3e-6
  k=np.where((self.lo[:,0]<=x+e)&(self.hi[:,0]>=x-e)&(self.lo[:,1]<=y+e)&(self.hi[:,1]>=y-e)&(abs(self.N[:,2])>1e-9))[0]
  dx=x-self.O[k,0];dy=y-self.O[k,1];den=self.N[k,2]
  a=(dx*self.B[k,1]-dy*self.B[k,0])/den
  b=(dy*self.A[k,0]-dx*self.A[k,1])/den
  test=(np.minimum(a,b)>-e)&(a+b<1+e)
  h=(self.O[k,2]+a*self.A[k,2]+b*self.B[k,2])[test];k=k[test]
  low=h[(h<z+.028)&(h>=z-.029)]
  floor=(low.max() if len(low) else None)
  higher=np.where((h>z+.028))[0]
  top=None;who=''
  if len(higher):
   j=higher[np.argmin(h[higher])]
   top=h[j];who=self.label(k[j])
  return floor,top,who
 def between(self,a,b):
  e=1e-6
  lo=np.minimum(a,b)-e;hi=np.maximum(a,b)+e
  k=np.where((self.lo<=hi).all(1)&(self.hi>=lo).all(1))[0]
  if not len(k):return []
  d=b-a;v=np.cross(d,self.B[k])
  det=np.einsum('ij,ij->i',self.A[k],v)
  ok=abs(det)>1e-10
  v=v[ok];k=k[ok];det=det[ok]
  p=a-self.O[k]
  q=np.cross(p,self.A[k])
  u=np.einsum('ij,ij->i',p,v)/det
  t=(q@d)/det
  lam=np.einsum('ij,ij->i',self.B[k],q)/det
  cut=(np.minimum(u,t)>=-e)&(u+t<1+e)&(lam>e)&(lam<1-e)
  return [self.label(i) for i in k[cut]]
def run(scene,mode):
 errors=[];rows=[];counts=Counter()
 pool={}
 def test(title,p,origin=(0,0,0),angle=0,kind='route',clear=2.0):
  p=place(p,origin,angle);bd=bounds(p)+nparray([[-.071,-.071,-.525],[.071,.071,4.82]])
  pool[title]=p
  fail=[];minimum=4.811;sag=0
  for begin in range(0,len(p),24):
   clip=p[begin:begin+25]
   ray=scene.crop(bounds(clip)+nparray([[-.071,-.071,-.525],[.071,.071,4.82]]))
   for j,pt in enumerate(clip[:24]):
    f,ceil,who=ray.ztest(pt)
    where=' @ '+str(pt.round(3).tolist())
    if f is None:fail.append('地面不连续'+where)
    else:sag=max(sag,abs(pt[2]-f))
    if ceil is not None:
     head=ceil-pt[2];minimum=min(minimum,head)
     if head<clear:fail.append('上方遮挡 '+who+' %.3fm'%head+where)
   for a,b in zip(clip,clip[1:]):
    for ht in [.257,.996,1.731,1.961]:
     shift=nparray([0,0,ht])
     bad=ray.between(a+shift,b+shift)
     if bad:fail.append('横向遮挡 '+','.join(sorted(set(bad)))+' @'+str((a+shift).round(3).tolist()))
  counts[kind]+=len(p)
  counts['segments']+=4*(len(p)-1)
  rows.append(dict(route=title,points=len(p),minimumHeadroom=round(float(minimum),4),maxSurfaceDelta=round(float(sag),4),errors=len(fail)))
  if fail:
   print(title,len(fail),*fail[:4],sep='   ');errors.extend(fail)
 for name,x,y,w,d,angle in [('芙蓉书院',-311.4,7.91,54.27,47.38,0),('墨池书院',-311.4,-61.26,55.71,47.02,0),('子云书院',-247.21,-25.51,52.96,48.36,180)]:
  lx=w/2-CX;ly=d/2-11.46
  at=(x,y,LAND)
  for lv in range(4):
   for side in (-1,1):
    for off in (-.712,0,.712):
     q=0 if side<0 else .5
     p=[(lx+side*CENTRE+off,ly+(Y0+RUN*(k+.5)/N if side<0 else Y1-RUN*(k+.5)/N),(lv+q+(k+1)/(N*2))*4.17)for k in range(N)]
     test('%s %d 层 %s 偏移 %+.3f'%(name,lv+1,'上行梯段' if side<0 else '折返梯段',off),p,at,angle,'treads')
   z=(lv+.5)*4.17
   turn=[(lx-CENTRE,ly+Y1+.036,z),(lx-CENTRE,ly+Y1+.694,z)]+[(lx+u,ly+Y1+1.446,z) for u in np.linspace(-CENTRE,CENTRE,13)]+[(lx+CENTRE,ly+Y1+.694,z),(lx+CENTRE,ly+Y1+.036,z)]
   test(name+' 第%d处半层转角'%(lv+1),turn,at,angle,'platform')
  for lv in range(5):
   z=lv*4.17
   test(name+' 第%d层走廊至楼梯'%(lv+1),[(lx+u,ly+1.512,z) for u in np.linspace(-3.294,1.716,18)],at,angle,'platform')
   test(name+' 第%d层楼梯至内院'%(lv+1),[(lx+.493,ly+v,z+(.04 if not lv and v<.01 else 0)) for v in np.linspace(-1.291,2.731,14)],at,angle,'platform')
 for name,x,y,deg,dy in [('毓秀苑',YY,GY,0,1.316),('含章楼',GX,HZ,-90,1.208)]:
  for u in (-.788,.0,.788):
   p=[(u,-dy-1.57,GF)]+[(u,-dy-1.41+(i+.5)*1.41/4,GF+(TOP-GF)*(i+1)/4) for i in range(4)]+[(u,t,TOP)for t in np.linspace(-dy+.06,3.091,21)]
   test(name+' 门口 %+.3f'%u,p,(x,y,0),deg)
 for u in (-.604,0,.604):
  p=[(FOY+u,-30.022,.224)]+[(FOY+u,-29.703+1.225*(i+.5)/3,.224+(F-.224)*(i+1)/3)for i in range(3)]+[(FOY+u,t,F) for t in np.linspace(-28.402,-15.3,37)]
  test('体育馆 球场侧门 %+.3f'%u,p,(X,Y,0))
  p=[(WEST-4.566,u,.092)]+[(WEST-4.163+1.982*(i+.5)/5,u,.103+(F-.103)*(i+1)/5)for i in range(5)]+[(WEST+t,u,F)for t in np.linspace(-2.11,2.003,17)]
  test('体育馆 西门 %+.3f'%u,p,(X,Y,0))
 for j,(a,b) in enumerate([((FOY,-15.279),(-20.134,-15.279)),((-20.134,-15.279),(-20.134,9.113)),((-20.134,-7.3),(-14.898,-7.3)),((-20.134,7.3),(-14.898,7.3))],1):
  test('体育馆 门厅、走廊和内门 '+str(j),[(*t,F) for t in np.linspace(a,b,33)],(X,Y,0))
 for name,x,y,deg,door in [('红旗连锁',XWEST,REDFACE,-90,RDOOR),('舞东风',XEAST,WUFACE,90,WDOOR)]:
  for u in (-.399,0,.399):
   p=[(door+u,t,.167)for t in np.linspace(-.447,.501,5)]+[(door+u,RECESS-.541+(i+.5)*.551/2,.167+(SUP-.167)*(i+1)/2) for i in range(2)]+[(door+u,t,SUP)for t in np.linspace(RECESS+.059,5.932,27)]
   test(name+' 入店 %+.3f'%u,p,(x,y,0),deg)
 for v in [-.421,.0,.421]:
  test('红旗连锁 石板路 %+.3f'%v,[(RDOOR+v,t,.171) for t in np.linspace(-6.244,-.425,24)],(XWEST,REDFACE,0),-90)
  p=geometry.LineString(wupath())
  sample=[]
  for j in range(22):
   a,b=p.interpolate(j/22,normalized=True),p.interpolate((j+1)/22,normalized=True)
   theta=math.atan2(b.y-a.y,b.x-a.x)
   sample.append(((a.x+b.x)*.5-v*sin(theta),(a.y+b.y)*.5+v*cos(theta),.186))
  test('舞东风 弧形步道 %+.3f'%v,sample,(XEAST,WUFACE,0),90)
 for name,path in [('双苑转角',[(YY,GY-3.227,GF),(YY,GY-8.441,GF),(YY,HZ-.279,GF),(-185.332,HZ-.279,GF),(GX-2.74,HZ-.279,GF)]),('进入前场',[(-207.836,122.499,GF),(-199.903,127.501,GF),(-196.143,129.393,GF),(-188.423,129.613,GF)])]:
  p=[]
  for a,b in zip(path,path[1:]):
   p.extend(np.linspace(a,b,int(math.dist(a,b)/.33)+2).tolist()[:-1])
  test(name,p+[path[-1]])
 # Additional entrance checks, with the proxy floor height on every riser derived independently.
 for x0 in [-1.181,2.554]:
  t=[(x0,-6.163,.061)]+[(x0,-6.044+2.72*(k+.5)/8,.064+1.146*(k+1)/8)for k in range(8)]+[(x0,u,1.21) for u in np.linspace(-3.224,4.421,26)]
  test('知辛堂 东侧首层 '+str(x0),t,(-280.12,94.24,0),90,'supplement')
 p=[(6.28,-1.686,1.21)]+[(6.512+9.182*(k+.5)/28,-1.686,1.21+4.85*(k+1)/28) for k in range(28)]+[(17.413,v,6.06)for v in np.linspace(-1.6,4.52,25)]
 test('知辛堂 二层室外楼梯',p,(-280.12,94.24,0),90,'supplement')
 for j,(lo,hi) in enumerate([(1.21,6.06),(6.06,11.0)]):
  h=(hi-lo)*.5
  p=[(-4.339,1.723,lo)]+[(-4.339,2.317+(i+.5)*4.613/15,lo+(i+1)*h/15) for i in range(15)]
  p+=[(u,7.974,lo+h) for u in np.linspace(-4.339,-1.635,9)]
  p+=[(-1.635,6.93-(i+.5)*4.613/15,lo+h+(i+1)*h/15) for i in range(15)]+[(-1.635,t,hi) for t in np.linspace(2.24,-7.954,16)]
  test('知辛堂 第%d层梯段'%(j+1),p,(-309.04,94.24,0),0,'supplement')
 p=[]
 for k in range(14):p.append((-7.296,-8.41+(k+.5)*5.75/14,.068+2.114*(k+1)/14))
 p+=[(-7.296,t,2.202) for t in np.linspace(-2.493,5.21,33)]
 test('博雅楼 西门前台阶',p,(-126.15,-58.12,0),-90,'supplement')
 from courses import courses
 routes=courses(pool)
 for i,tour in enumerate(routes):
  test('路线 %02d '%(i+1)+tour['label'],tour['points'],kind='guide')
 (build/('guide-'+mode+'.json')).write_text(json.dumps(routes,ensure_ascii=False,separators=(',',':')),'utf8')
 report=dict(mode=mode,counts=dict(counts),errors=len(errors),checks=rows,errors_sample=errors[:42])
 print(mode,'samples',dict(counts),'errors',len(errors),'min headroom',min(c['minimumHeadroom'] for c in rows))
 return report
if __name__=='__main__':
 result=[]
 for mode in (['blender','web'] if '--all' in sys.argv else ['blender']):
  result.append(run(Scene(mode),mode))
 (build/'walkcheck.json').write_text(json.dumps(result,indent=1,ensure_ascii=False),encoding='utf8')
 if any(x['errors'] for x in result):raise SystemExit(1)
 if '--all' in sys.argv:
  routes=(build/'guide-blender.json').read_bytes()
  assert routes==(build/'guide-web.json').read_bytes()
  (Path(__file__).resolve().parent/'viewer/routes.json').write_bytes(routes)
