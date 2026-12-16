"""Cast against the re-opened Blender scene or fresh GLB import, independent of the source cache.
Blender 4.5.3, run with -P verify_saved.py, optionally followed by -- glb.
"""
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import numpy as np
import bpy,json,sys
here=Path(__file__).resolve().parent
build=here.parent.parent/'工作区/build'
build.mkdir(exist_ok=True,parents=True)
glb='glb' in sys.argv
if glb:
 bpy.ops.wm.read_factory_settings(use_empty=True)
 bpy.ops.import_scene.gltf(filepath=str(here.parent/'成都七中高新校区.glb'))
bpy.context.view_layer.update()
sc=bpy.context.scene
deps=bpy.context.evaluated_depsgraph_get()
shapes=[]
for ob in sc.objects:
 if ob.type!='MESH' or '影棚地面' in ob.name:continue
 xyz=np.array([ob.matrix_world@Vector(v) for v in ob.bound_box])
 shapes.append((xyz.min(0),xyz.max(0),ob))
lo,hi=[np.stack([a[k]for a in shapes]) for k in range(2)]
cache={};errors=[];rows=[];nchecks=0
def fits(mn,mx):
 return np.nonzero(((lo<=mx+.007)&(hi>=mn-.007)).all(1))[0]
def hit(bunch,a,b):
 global nchecks
 nchecks+=1
 av,bv=Vector(a),Vector(b)
 mn=np.minimum(a,b);mx=np.maximum(a,b)
 for k in bunch:
  if (mn>hi[k]+.004).any() or (mx<lo[k]-.004).any():continue
  ob=shapes[k][2];uid=ob.data.as_pointer()
  if uid not in cache:cache[uid]=BVHTree.FromObject(ob,deps)
  inv=ob.matrix_world.inverted_safe()
  base=inv@av
  delta=inv@bv-base
  if delta.length<.00001:continue
  p,n,i,d=cache[uid].ray_cast(base,delta.normalized(),delta.length)
  if i is not None:return ob.name
 return None
up=np.array([0,0,1.0])
routes=json.loads((here/'viewer/routes.json').read_text('utf8'))
for route in routes:
 title=route['label'];points=np.array(route['points'])
 n=len(errors);nc=nchecks
 for a,b in zip(points, list(points[1:])+[None]):
  other=a if b is None else b
  ids=fits(np.minimum(a,other)-.06*up,np.maximum(a,other)+2.03*up)
  if not hit(ids,a+.033*up,a-.036*up):errors.append([title,a.tolist(),'floor'])
  roof=hit(ids,a+.037*up,a+1.999*up)
  if roof:errors.append([title,a.tolist(),'head',roof])
  if b is None:continue
  for dh in (.257,.996,1.569,1.961):
   obj=hit(ids,a+up*dh,b+up*dh)
   if obj:errors.append([title,a.tolist(),'segment',dh,obj])
 rows.append({'name':title,'samples':len(points),'rays':nchecks-nc,'errors':len(errors)-n})
 print(rows[-1],flush=True)
form='glb' if glb else ('lite' if 'lite' in sys.argv else 'blend')
out={'file':form,'app':bpy.app.version_string,'rays':nchecks,'points':sum(r['samples'] for r in rows),'paths':rows,'errors':len(errors),'examples':errors[:35]}
(build/('check-saved-'+form+'.json')).write_text(json.dumps(out,ensure_ascii=False,indent=2),'utf8')
print(form,nchecks,'rays against',len(cache),'meshes',len(errors),'errors',errors[:2])
assert not errors
