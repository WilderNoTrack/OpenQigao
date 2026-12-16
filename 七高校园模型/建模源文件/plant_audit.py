from geometry import *
def ranges(room,pad=0):
 x,y,z=room['center']
 d=room['kind']=='寝室'
 u=(1.855 if d else 3.812)*room['scale'][0]+pad
 v=(3.288 if d else 4.378)*room['scale'][1]+pad
 if abs(room['yaw'])%180>1.:u,v=v,u
 return [x-u,y-v,z-.04,x+u,y+v,z+(3.24 if d else 3.781)]
def near(bounds,v):
 a=v.min(0);b=v.max(0)
 return np.flatnonzero(((b>=bounds[:,:3])&(a<=bounds[:,3:])).all(axis=1))
def inside(bounds,v):
 keep=np.zeros(len(v),bool)
 for i in near(bounds,v):
  a,b,c,d,e,f=bounds[i]
  x,y,z=v.T
  keep|=((x>a)&(y>b)&(z>c)&(x<d)&(y<e)&(z<f))
 return keep
def test(rooms,data):
 bounds=np.array([ranges(k,.095) for k in rooms])
 for g,n,k,p,a,s,l in data['objects']:
  if not g.startswith(('15','16','23')):continue
  if not len(near(bounds,np.array(p)[None]+np.array([[-10,-10,-1],[10,10,23]]))):continue
  m=data['meshes'][k];t=radians(a);c=cos(t);d=sin(t)
  v=m['v']*s@np.array([[c,d,0],[-d,c,0],[0,0,1]])+p
  bad=inside(bounds,v)
  if bad.sum():print(n,l,np.round(p,2),bad.sum(),len(v))
if __name__=='__main__':
 test(json.loads((build/'rooms.json').read_text('utf8')),pickle.load(open(build/'campus.pkl','rb')))
def trim(rooms):
 # Keep measured planting centres. First vary scale around the trunk. A tree tight against
 # a facade has its overhang pruned locally instead of shrinking the opposite crown too.
 limits=np.array([ranges(k,.166) for k in rooms])
 def apply(idx,sc,kn=None):
  pair=objects[idx]
  g,n,k,p,a,_,l=pair
  objects[idx]=(g,n,kn or k,p,a,sc,l)
 def canopy(idx):
  g,n,k,p,a,s,l=objects[idx]
  t=radians(a);c=cos(t);d=sin(t)
  R=np.array([[c,d,0],[-d,c,0],[0,0,1]])
  return meshes[k]['v']*s@R+p,R
 count=0;custom=0
 twins={(g,n,p,a,s):i for i,(g,n,k,p,a,s,l) in enumerate(objects) if l=='web'}
 for idx,(g,n,k,p,a,s,l) in enumerate(objects):
  if not g.startswith(('15','23')) or l!='blender':continue
  if not len(near(limits,np.array(p)[None]+np.array([[-10,-10,-1],[10,10,22]]))):continue
  pair=(idx,twins[g,n,p,a,s])
  assert objects[pair[1]][1]==n and objects[pair[1]][-1]=='web'
  data=[canopy(i)[0] for i in pair]
  if not any(np.any(inside(limits,v)) for v in data):continue
  count+=1
  if g.startswith('23'):
   for i in pair:
    gg,nn,kk,pp,aa,ss,ll=objects[i]
    objects[i]=(gg,nn,kk,(pp[0]-.365,pp[1],pp[2]),aa,ss,ll)
   continue
  for kr in (.975,.936,.893,.828,.745,.68):
   if not any(np.any(inside(limits,(v-p)*[kr,kr,1.]+p)) for v in data):
    for i in pair:apply(i,(s[0]*kr,s[1]*kr,s[2]))
    break
  else:
   custom+=1
   for i in pair:
    v,R=canopy(i)
    # Saturate only the part of a branch which points into a room, in the horizontal plane.
    for row in near(limits,v):
     mn=limits[row,:3];mx=limits[row,3:]
     if not (((v>=mn)&(v<=mx)).all(axis=1)).any():continue
     delta=np.maximum(mn-p,p-mx)
     ax=int(np.argmax(delta[:2]))
     d=delta[ax]-.076
     assert d>.133,(n,p,ax,d)
     sign=1 if p[ax]<mn[ax] else -1
     h=(v[:,ax]-p[ax])*sign
     k0=d*.546;ok=h>k0
     v[ok,ax]=p[ax]+sign*(k0+(d-k0)*(1-np.exp(-(h[ok]-k0)/(d-k0))))
    key=objects[i][2]
    new='窗边修剪'+str(idx)+'·'+key
    meshes[new]=dict(meshes[key],v=((v-p)@R.T/s).astype('f4'))
    apply(i,s,new)
 print('window canopy corrections',count,'local trims',custom,flush=True)
