"""Detect unrelated crossing geometry, even outside aisles (e.g. behind desks).
Uses the triangles of all non-matching objects, including plantings and roofs.
"""
from verify_walk import *
def cut(tri,lo,hi):
 poly=list(tri)
 for i in range(3):
  for sign,p in [(1,lo[i]),(-1,hi[i])]:
   new=[]
   for a,b in zip(poly,poly[1:]+poly[:1]):
    u=(a[i]-p)*sign;v=(b[i]-p)*sign
    if u>=0:new.append(a)
    if (u>=0)!=(v>=0):new.append(a+u/(u-v)*(b-a))
   poly=new
   if not poly:return None
 return np.array(poly)
def inspect(mode):
 S=Scene(mode)
 rooms=json.loads((build/'rooms.json').read_text('utf8'))
 stats=Counter()
 found=[]
 for row in rooms:
  name=row['id'];dorm=row['kind']=='寝室'
  lo,hi=([-1.821,-3.197,.025],[1.821,3.115,3.145]) if dorm else ([-3.623,-4.313,.024],[3.746,4.339,3.683])
  p=nparray(row['center']);s=nparray(row['scale'])
  bd=bounds(place(np.array([lo,hi]),p,row['yaw'],s))
  ray=S.crop(bd)
  if ray is None:continue
  uninvited=[i for i in np.unique(ray.I) if not ray.items[i][1].startswith(name+'｜')]
  if not uninvited:continue
  ids=np.where(np.isin(ray.I,uninvited))[0]
  for i in ids:
   poly=cut(ray.tr[i],*bd)
   if poly is None:continue
   a,b=bounds(place(poly-p,(0,0,0),-row['yaw'])/s)
   found.append([name,ray.label(i),list(a.round(3)),list(b.round(3))])
   stats[ray.label(i)]+=1
 print(mode,len(rooms),'rooms,',len({r[0] for r in found}),'affected,',len(found),'triangles')
 print(stats.most_common(14))
 for key,q in stats.most_common(16):
  print(next(r for r in found if r[1]==key))
 (build/('volume-'+mode+'.json')).write_text(json.dumps(dict(rooms=len(rooms),affected=len({r[0] for r in found}),triangles=len(found),issues=found),ensure_ascii=False),'utf8')
 return len(found)
if __name__=='__main__':
 sys.exit(bool(inspect('web' if '--lite' in sys.argv else 'blender')))
