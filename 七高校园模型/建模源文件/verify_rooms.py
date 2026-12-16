"""Check each room and link from the actual triangles, including surrounding objects.
Validates both long and short segments, breaks long/angled trajectories into small BV areas first.
"""
from verify_walk import *
from walkdesign import *
from itertools import chain
def validate(mode='blender'):
 S=Scene(mode)
 rooms=json.loads((build/'rooms.json').read_text('utf8'))
 stats=Counter()
 errors=[];samples=[]
 def test(label,leg,tag):
  if not leg:return
  original=len(errors)
  pts=[leg[0]]
  for a,b in zip(leg,leg[1:]):
   n=math.ceil(dist(a,b)/.205)
   pts+=np.linspace(a,b,n+1).tolist()[1:]
  stats[tag]+=1;stats['points']+=len(pts)
  for start in range(0,len(pts)-1,65):
   q=nparray(pts[start:start+66]);region=bounds(q)+np.array([[-.055,-.055,-.31],[.055,.055,2.195]])
   ray=S.crop(region)
   if not ray:errors.append([label,'No surface',q[0].tolist()]);continue
   for i,pt in enumerate(q):
    f,c,obj=ray.ztest(pt)
    if f is None:errors.append([label,'floor',pt.round(3).tolist()])
    if c is not None and c-pt[2]<1.999:errors.append([label,obj,pt.round(3).tolist(),c-pt[2]])
    if i:
     for h in (.278,1.024,1.599,1.935):
      offset=np.array([0,0,h])
      bad=ray.between(q[i-1]+offset,pt+offset)
      if bad:errors.append([label,'lateral',pt.round(3).tolist(),h,bad[0]])
   if len(errors)>original+12:break
  if len(errors)>original and len(samples)<24:
   print(label,len(errors)-original,errors[original][1:],flush=True)
   samples.append(errors[original])
 if '--academy' in sys.argv or '--no-links' not in sys.argv:
  for label,leg in academy_check():test(label,leg,'link')
  for label,idx,leg in academy_paths(rooms):test(label,leg,'path')
 if '--academy' not in sys.argv:
  from dormpaths import core_check
  # Full flight/turn verification is performed in verify_walk on individual tread midpoints.
  for label,leg in core_check():
   if '层楼梯' not in label:test(label,leg,'dormcorridor')
 for k in rooms:
  if '--quick' in sys.argv and k['level']!=3: continue
  if '--dorm' in sys.argv and k['kind']=='教室':continue
  test(k['id'],k['walk'],k['kind'])
 stats['failures']=len(errors)
 print(dict(stats),flush=True)
 (build/('check-rooms-'+mode+'.json')).write_text(json.dumps({'totals':dict(stats),'failures':errors[:120],'examples':samples},ensure_ascii=False,indent=1),'utf8')
 return not errors
if __name__=='__main__':
 sys.exit(0 if validate() else 1)
