"""Reopen a saved project in Blender and check timeline markers, mesh data and linked assets.
With -- glb, import the interchange model into an empty scene as an independent check.
"""
from pathlib import Path
import bpy,sys,os,json,math,mathutils
root=Path(__file__).resolve().parent.parent
build=root.parent/'工作区'/'build'
build.mkdir(exist_ok=True,parents=True)
check_glb='glb' in sys.argv
if check_glb:
 bpy.ops.wm.read_factory_settings(use_empty=True)
 bpy.ops.import_scene.gltf(filepath=str(root/'成都七中高新校区.glb'))
bpy.context.view_layer.update()
scene=bpy.context.scene
ob=list(scene.objects)
geo=[o for o in ob if o.type=='MESH']
cameras=[o for o in ob if o.type=='CAMERA']
mesh_ids={o.data.name for o in geo}
report={'file':('GLB' if check_glb else 'BLEND'),'version':bpy.app.version_string,'collections':len(bpy.data.collections),
 'objects':len(ob),'meshes':len(mesh_ids),'meshInstances':len(geo),'cameras':len(cameras),
 'materials':len(bpy.data.materials),'lights':len(bpy.data.lights),'trianglesWithInstances':0,
 'linkedLibraries':len(bpy.data.libraries),'markers':len(scene.timeline_markers)}
sizes={}
for k in mesh_ids:
 m=bpy.data.meshes[k]
 assert len(m.vertices)>0 and len(m.polygons)>0,k
 sizes[k]=sum(p.loop_total-2 for p in m.polygons)
report['trianglesWithInstances']=sum(sizes[o.data.name] for o in geo)
report['trianglesUnique']=sum(sizes.values())
coords=[o.matrix_world@mathutils.Vector(p) for o in geo if '影棚地面' not in o.name and not o.name.startswith('街区远景') for p in o.bound_box]
report['min']=[round(min(v[i] for v in coords),2) for i in range(3)]
report['max']=[round(max(v[i] for v in coords),2) for i in range(3)]
report['unpackedFiles']=[i.filepath for i in bpy.data.images if i.source=='FILE' and not i.packed_file and i.filepath]
report['timelineOK']=True
if not check_glb:
 for marker in sorted(scene.timeline_markers,key=lambda m:m.frame):
  scene.frame_set(marker.frame)
  if scene.camera!=marker.camera:
   report['timelineOK']=False
   print('Mismatch',marker.frame,scene.camera.name,marker.camera.name)
 scene.frame_set(1)
 assert scene.camera==next(m for m in scene.timeline_markers if m.frame==1).camera
 report['savedFrame']=scene.frame_current
 report['scope']=list(sorted(c.name for c in scene.collection.children))
 report['defaultView']=[(a.spaces.active.region_3d.view_perspective,a.spaces.active.shading.color_type) for a in bpy.context.screen.areas if a.type=='VIEW_3D'] if bpy.context.screen else None
assert len(cameras)==99
if not check_glb:
 assert sorted(m.frame for m in scene.timeline_markers)==list(range(1,100))
assert report['max'][2]<45 and report['max'][2]>26
assert report['min'][0]<-357
assert not report['unpackedFiles'] and not report['linkedLibraries']
fn=report['file']+'-'+bpy.app.version_string[:3]+'.json'
(build/fn).write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf8')
print('Verified',report,flush=True)
assert report['timelineOK']
