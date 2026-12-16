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
report={'file':('GLB' if check_glb else ('LITE' if 'lite' in sys.argv else 'BLEND')),'version':bpy.app.version_string,'collections':len(bpy.data.collections),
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
 report['savedFrame']=scene.frame_current
 report['savedCamera']=scene.camera.name
 assert report['savedFrame']==103 and scene.camera.name.startswith('103')
 def furniture_flags(level):
  if ' · ' in level.name and level.name.endswith('F'):
   yield level
  for c in level.children:yield from furniture_flags(c)
 groups=list(furniture_flags(bpy.context.view_layer.layer_collection))
 report['renderGroups']=[l.name for l in groups if not l.collection.hide_render and not l.exclude]
 report['viewportGroups']=[l.name for l in groups if not l.hide_viewport]
 assert len(report['renderGroups'])==27
 assert len(report['viewportGroups'])==(5 if 'lite' in sys.argv else 27)
 for marker in sorted(scene.timeline_markers,key=lambda m:m.frame):
  scene.frame_set(marker.frame)
  if scene.camera!=marker.camera:
   report['timelineOK']=False
   print('Mismatch',marker.frame,scene.camera.name,marker.camera.name)
 scene.frame_set(1)
 assert scene.camera==next(m for m in scene.timeline_markers if m.frame==1).camera
 scene.frame_set(report['savedFrame'])
 report['scope']=list(sorted(c.name for c in scene.collection.children))
 report['defaultView']=[(a.spaces.active.region_3d.view_perspective,a.spaces.active.shading.color_type) for a in bpy.context.screen.areas if a.type=='VIEW_3D'] if bpy.context.screen else None
expected=len(json.loads((build/'cameras.json').read_text('utf8')))
assert expected==116 and len(cameras)==expected
if not check_glb:
 room_meshes=[o for o in geo if '模块' in o]
 report['interiorInstances']=len(room_meshes)
 report['uniqueRoomDetails']=len({o.data.name for o in room_meshes})
 report['roomCount']=len({o.get('房间') for o in room_meshes})
 assert report['roomCount']==825
 assert len(room_meshes)==3105
 assert len({o.data.name for o in room_meshes})<=20
 report['roomGroups']=sorted(c.name for c in bpy.data.collections if c.name.endswith('F') and ' · ' in c.name)
 assert len(report['roomGroups'])==27
 report['litRooms']={}
 for key,n in [('教室 · 九组顶灯',195),('寝室 · 双排顶灯',630)]:
  mat=bpy.data.materials.get(key)
  assert mat is not None and mat.use_nodes
  lit=[o for o in geo if key in o.data.materials]
  assert len(lit)==n,(key,len(lit),n)
  assert mat.node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value>10
  report['litRooms'][key]=len(lit)
if not check_glb:
 assert sorted(m.frame for m in scene.timeline_markers)==list(range(1,expected+1))
assert report['max'][2]<45 and report['max'][2]>26
assert report['min'][0]<-357
assert not report['unpackedFiles'] and not report['linkedLibraries']
fn=('LITE' if 'lite' in sys.argv else report['file'])+'-'+bpy.app.version_string[:3]+'.json'
(build/fn).write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf8')
print('Verified',report,flush=True)
assert report['timelineOK']
