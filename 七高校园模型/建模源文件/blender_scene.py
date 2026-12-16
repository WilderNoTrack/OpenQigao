"""Run with Blender 4.5 LTS in background. No add-ons, network or external textures."""
import bpy, numpy as np, pickle, sys, os, math, mathutils, time, json
from pathlib import Path
from mathutils import Vector
from math import *
root=Path(__file__).resolve().parent.parent
build=root.parent/'工作区'/'build'
dest=root/'模型渲染'
dest.mkdir(exist_ok=True)
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def flag(k,default=''):return args[args.index(k)+1] if k in args else default
def rgb(hex):
 def comp(x):
  c=int(x,16)/255
  return c/12.92 if c<.04045 else ((c+.055)/1.055)**2.4
 return tuple(comp(hex[i:i+2]) for i in [0,2,4])+(1.,)
def intensity(c,f):return tuple(min(1.,t*f) for t in c[:3])+(1.,)
def matbuild(k,spec):
 mat=bpy.data.materials.new(k)
 col=rgb(spec['col']);kind=spec['kind']
 mat.diffuse_color=col;mat.metallic=spec['metal'];mat.roughness=spec['rough']
 mat.use_nodes=True;tree=mat.node_tree;N=tree.nodes;L=tree.links
 bs=N.get('Principled BSDF');bs.location=(370,0)
 out=N.get('Material Output');out.location=(920,0)
 bs.inputs['Base Color'].default_value=col
 bs.inputs['Metallic'].default_value=spec['metal']
 bs.inputs['Roughness'].default_value=spec['rough']
 def node(typ,x,y):
  t=N.new('ShaderNode'+typ);t.location=x,y;return t
 def link(a,b):L.new(a,b)
 def mix(sock,p,q,x,y):
  t=node('MixRGB',x,y);link(sock,t.inputs[0]);t.inputs[1].default_value=p;t.inputs[2].default_value=q;return t.outputs[0]
 def noise(sock,scale,x,y,detail=3,rough=.56):
  t=node('TexNoise',x,y)
  link(sock,t.inputs[0]);t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=detail;t.inputs['Roughness'].default_value=rough
  return t.outputs[0]
 def bump(sock,strength=.32,dist=.018,invert=False):
  t=node('Bump',92,-354);t.inputs[0].default_value=strength;t.inputs[1].default_value=dist;t.invert=invert
  link(sock,t.inputs['Height']);link(t.outputs[0],bs.inputs['Normal'])
 def mult(sock,mask,x,y):
  t=node('MixRGB',x,y);t.blend_type='MULTIPLY';t.inputs[0].default_value=1
  link(sock,t.inputs[1]);link(mask,t.inputs[2]);return t.outputs[0]
 if kind in ('turf','rubber','bush','soil','asphalt','paver','bark'):bs.inputs['Specular IOR Level'].default_value=.108
 if kind in ['brick','paver','roof','rib','stone','glassbrick','parquet']:
  uv=node('TexCoord',-1170,120).outputs['UV']
  width,height,seam,offset,grit={
   'brick':(.24,.065,.0033,.5,.92),'paver':(.235,.116,.0043,.5,1.2),
   'roof':(.262,.193,.009,0,.49),'rib':(.31,18.,.012,0,.7),
   'stone':(.87,.49,.004,0,.49),'glassbrick':(.233,.233,.009,0,1.36),'parquet':(1.5,.135,.003,.54,.46)}[kind]
  t=node('TexBrick',-835,150);link(uv,t.inputs['Vector'])
  t.inputs['Scale'].default_value=1.;t.inputs['Brick Width'].default_value=width;t.inputs['Row Height'].default_value=height
  t.inputs['Mortar Size'].default_value=seam;t.inputs['Mortar Smooth'].default_value=.32
  t.inputs['Color1'].default_value=intensity(col,.79 if kind!='stone' else .94)
  t.inputs['Color2'].default_value=intensity(col,1.21 if kind!='stone' else 1.05)
  t.inputs['Mortar'].default_value=rgb('A5806D') if kind=='brick' else intensity(col,grit)
  t.offset=offset;t.offset_frequency=2
  f=noise(uv,1.20,-808,-271)
  broad=mix(f,(.69,.68,.66,1),(1.25,1.24,1.22,1),-557,-43)
  m=mult(t.outputs[0],broad,-284,110)
  link(m,bs.inputs['Base Color']);bump(t.outputs['Fac'],.38,.012 if kind=='brick' else .024,True)
 elif kind in ['asphalt','cement','stucco','turf','rubber','wood','soil','rock','bark','bush','water','fabric']:
  uv=node('TexCoord',-1230,100).outputs['Object']
  scale={'asphalt':1,'cement':2,'stucco':2.82,'turf':.54,'rubber':2.,'wood':8.,'soil':1.8,'rock':2,'bark':5,'bush':3.2,'water':.72,'fabric':13}[kind]
  var={'turf':.53,'rock':.55,'bark':.64,'bush':.67,'cement':.24,'asphalt':.32,'water':.44,'stucco':.16}.get(kind,.3)
  if kind in ('bark','wood','water'):
   m=node('VectorMath',-1020,32);m.operation='MULTIPLY';m.inputs[1].default_value=(2.5,2.5,.27) if kind=='bark' else (.55,3,1.5)
   link(uv,m.inputs[0]);uv=m.outputs[0]
  low=noise(uv,scale,-763,130,5)
  hi=noise(uv,scale*42,-754,-206,3,.74)
  c1=mix(low,intensity(col,1.-var),intensity(col,1.+var),-470,197)
  c2=mix(hi,(.61,.61,.60,1),(1.36,1.36,1.34,1),-483,-35)
  link(mult(c1,c2,-173,125),bs.inputs['Base Color'])
  if kind=='water':bump(low,.34,.052)
  else:bump(hi,.37 if kind in ('turf','bush','bark','rock') else .19,.033 if kind in ('turf','bark','rock','bush') else .009)
 elif kind in ('skylight','glass','clear','curtain'):
  # Opaque reflections for exterior window bays, filtered light through the occupied roof lantern.
  if kind in ('skylight','clear'):
   tr=node('BsdfTransparent',392,-520);tr.inputs[0].default_value=(.983,.997,.998,1) if k in ('shopglass','roompane') else (.952,.98,.99,1) if k=='milky' else (.77,.86,.9,1)
   m=node('MixShader',682,52);m.inputs[0].default_value=.51 if kind=='skylight' else (.942 if k in ('shopglass','roompane') else .832 if k=='milky' else .62)
   link(bs.outputs[0],m.inputs[1]);link(tr.outputs[0],m.inputs[2]);link(m.outputs[0],out.inputs['Surface'])
  elif kind=='curtain':
   bs.inputs['Coat Weight'].default_value=.33;bs.inputs['Coat Roughness'].default_value=.11
 elif kind=='lamp':
  bs.inputs['Emission Color'].default_value=col;bs.inputs['Emission Strength'].default_value=2.
 elif kind=='leaf':
  bs.inputs['Specular IOR Level'].default_value=.21
  bs.inputs['Emission Color'].default_value=col
  bs.inputs['Emission Strength'].default_value=.061
 return mat
def meshdata(name,buf):
 m=bpy.data.meshes.new(name)
 v=buf['v'];f=buf['f'];n=len(f);mask=f[:,3]!=-1
 cnt=mask.astype(np.int32)+3
 offsets=np.cumsum(cnt,dtype=np.int32)-cnt
 use=f[f>=0]
 m.vertices.add(len(v));m.vertices.foreach_set('co',v.reshape(-1))
 m.loops.add(len(use));m.loops.foreach_set('vertex_index',use)
 m.polygons.add(n);m.polygons.foreach_set('loop_start',offsets)
 for k in buf['materials']:m.materials.append(mats[k])
 m.polygons.foreach_set('material_index',buf['m'].astype(np.int32))
 m.polygons.foreach_set('use_smooth',buf['smooth'])
 m.update(calc_edges=True)
 if 'check' in args:
  if m.validate(verbose=False):print('repaired',name,flush=True)
 # per-face metrical projection. Project the roof parallel to the ridge.
 if any(palette[k]['kind'] in ('brick','paver','roof','rib','stone','glassbrick','parquet') for k in buf['materials']) and len(m.polygons)==n:
  normals=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
  a=np.argmax(np.abs(normals),axis=1)
  selector=np.repeat(a,cnt)
  px=v[use]
  uv=np.column_stack([np.where(selector==0,px[:,1],px[:,0]),np.where(selector==2,px[:,1],px[:,2])]).astype(np.float32)
  roof=(np.abs(normals[:,0])>np.abs(normals[:,1]))&(a==2)
  if np.any(roof):
   b=np.repeat(roof,cnt);uv[b]=uv[b,::-1]
  layer=m.uv_layers.new(name='米制分面')
  layer.data.foreach_set('uv',uv.ravel())
 return m
class ArrayReader(pickle.Unpickler):
 def find_class(self,module,name):
  if np.__version__.startswith('1.'):module=module.replace('numpy._core','numpy.core')
  return super().find_class(module,name)
def create():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 sc=bpy.context.scene;sc.name='七高 · 建筑与景观'
 sc.unit_settings.system='METRIC';sc.unit_settings.scale_length=1.0
 global palette,mats
 with (build/(flag('model','campus')+'.pkl')).open('rb') as file:db=ArrayReader(file).load()
 palette=db['palette'];mats={}
 meshes={};shelves={};rooms={}
 detail=bpy.data.collections.new('25 室内陈设｜按楼层显示')
 sc.collection.children.link(detail);detail.color_tag='COLOR_04'
 def room_layer(name,pos):
  parts=name.split('·')
  bldg=parts[0][:4] if '书院' in parts[0] else parts[0][:3]
  deck=bldg+' · '+parts[1]
  if bldg not in rooms:
   co=bpy.data.collections.new(bldg+' · 家具');detail.children.link(co);rooms[bldg]=co
  if deck not in rooms:
   co=bpy.data.collections.new(deck);rooms[bldg].children.link(co);rooms[deck]=co
   co.color_tag='COLOR_0'+str(int(parts[1][0]))
  return rooms[deck]
 for group,name,asset,pos,angle,scale,lod in db['objects']:
  if lod=='web':continue
  if group not in shelves:
   co=bpy.data.collections.new(group);sc.collection.children.link(co);shelves[group]=co
   co.color_tag='COLOR_%02d'%(1+(len(shelves)-1)%8)
   print('collection',group,flush=True)
  if asset not in meshes:
   buf=db['meshes'][asset]
   for k in buf['materials']:
    if k not in mats:mats[k]=matbuild(k,palette[k])
   model=meshes[asset]=meshdata(asset,buf)
   # Use the actual luminaires in each shared mesh. No per-room lamp objects or
   # script handlers are needed, including when rendering a previously hidden floor.
   if 'ledwhite' in buf['materials'] and asset.startswith(('室内陈设｜教室','寝室结构｜')):
    study=asset.startswith('室内陈设｜教室')
    light=mats['ledwhite'].copy()
    light.name='教室 · 九组顶灯' if study else '寝室 · 双排顶灯'
    light.cycles.emission_sampling='FRONT'
    shader=light.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Emission Color'].default_value=(1.,.954,.891,1.)
    shader.inputs['Emission Strength'].default_value=38. if study else 93.
    model.materials[buf['materials'].index('ledwhite')]=light
  ob=bpy.data.objects.new(name,meshes[asset])
  ob.location=pos;ob.rotation_euler[2]=radians(angle);ob.scale=scale
  is_furniture=asset.startswith(('室内陈设｜','室内近景｜','室内点缀｜'))
  target=room_layer(name,pos) if is_furniture else shelves[group]
  target.objects.link(ob)
  if is_furniture:
   ob['房间']=name.rsplit('｜',1)[0]
   ob['模块']=asset
  if group.startswith('21 '):ob.hide_viewport=True;ob.hide_select=True
 c=bpy.data.collections.new('00 取景机位');sc.collection.children.link(c)
 lc=bpy.data.collections.new('00 室内采光');sc.collection.children.link(lc)
 for label,pos,energy,size,color,dr in db.get('lights',[]):
  ld=bpy.data.lights.new(label,'AREA')
  if label in ('教室灯组','寝室顶灯','窗边天光'):energy*=.15
  ld.shape='DISK';ld.energy=energy;ld.color=color;ld.size=size
  lb=bpy.data.objects.new(label,ld);lb.location=pos;lb.rotation_euler=Vector(dr).to_track_quat('-Z','Y').to_euler();lc.objects.link(lb)
 sc.frame_end=max(1,len(db['cameras']))
 for i,cam in enumerate(db['cameras'],1):
  cd=bpy.data.cameras.new(cam['name']);ob=bpy.data.objects.new(cam['name'],cd);c.objects.link(ob)
  cd.lens=cam['lens'];cd.sensor_width=36;cd.clip_end=36000;cd.clip_start=.09
  cd.shift_y=cam['shift'];cd.display_size=1.4
  if cam.get('ortho'):cd.type='ORTHO';cd.ortho_scale=cam['ortho']
  ob.location=cam['pos'];ob.rotation_euler=(Vector(cam['target'])-ob.location).to_track_quat('-Z','Y').to_euler()
  if 'quaternion' in cam:ob.rotation_euler=mathutils.Quaternion(cam['quaternion']).to_euler()
  m=sc.timeline_markers.new(cam['name'],frame=i);m.camera=ob
  if i==1:sc.camera=ob
 sc.frame_set(103)
 sc.camera=next(m.camera for m in sc.timeline_markers if m.frame==103)
 how=bpy.data.texts.new('阅读我｜机位目录')
 how.write('成都七中高新校区  ·  盛安街 666 号\n\n从影像推算的建筑与景观模型，尺寸、室内和植物为近似值。\n单位为米。+X 向东，+Y 向北，Z 为高度。原点是足球场中圈。\n\n小键盘 0 进入相机视图，切换对应帧即可换机位。\n小键盘 7 切到俯视，选中物体后按小键盘句点聚焦。\n图层 15、16、23 控制植被，21 为仅供渲染的影棚衬底。\n38 到 45 帧为航拍机位，85 到 88 帧为宿舍前场的视频机位，复核时请切至 1920 × 1080。\n重点修订可先看 73、75 帧体育馆，22、54 帧宿舍入口，78、80 帧两家超市，81 至 84 帧教学楼楼梯。\n商店具体铺位、部分门窗和室内排布按影像推测。\n其余透视机位采用 16∶10 构图，33 为正交总图。\n\n')
 how.write('本版从第 103 帧四楼露台打开。第 100 到 108 帧可复核三院接口，109 到 116 帧是两苑室内。\n')
 how.write('陈设按建筑和楼层收入第 25 集合。关掉某层的眼睛可以加速编辑，关闭眼睛不会影响最终渲染。\n')
 how.write('同类房间共享网格。只改单间时先选中物体，然后使用 物体 → 关系 → 使其独立化 → 物体与数据。\n')
 how.write('室内灯具由共享材质“教室 · 九组顶灯”和“寝室 · 双排顶灯”驱动。用 Cycles 渲染可见。\n')
 how.write('跨院二、三层和四层露台是影像推定。五层暂保留院内段。所有房号和开间用途为模型编码。\n\n')
 for cam in db['cameras']:how.write(cam['name']+'\n')
 # Directional daylight and a sky dome, with a separate backdrop for the camera.
 w=bpy.data.worlds.new('成都 · 初夏晴午');sc.world=w;w.use_nodes=True;N=w.node_tree.nodes;L=w.node_tree.links
 sky=N.new('ShaderNodeTexSky');sky.location=(-420,75)
 try:sky.sky_type='NISHITA'
 except:pass
 sky.sun_elevation=radians(46);sky.sun_rotation=radians(131)
 sky.air_density=1.06;sky.dust_density=1.86;sky.ozone_density=1.12
 sky.sun_disc=False
 back=N.get('Background');L.new(sky.outputs[0],back.inputs[0]);back.inputs[1].default_value=.265
 sun=bpy.data.lights.new('日照','SUN');sun.energy=4.65;sun.angle=radians(1.68)
 sun.color=(1.0,.907,.76)
 light=bpy.data.objects.new('日照 | 东南',sun);light.rotation_euler=Vector((-.49,.67,-1.12)).to_track_quat('-Z','Y').to_euler()
 c.objects.link(light)
 sc.render.engine='CYCLES'
 sc.render.resolution_x=2400;sc.render.resolution_y=1500;sc.render.resolution_percentage=100
 sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB'
 sc.cycles.samples=40;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.cycles.diffuse_bounces=3;sc.cycles.glossy_bounces=2
 sc.cycles.transparent_max_bounces=6
 sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.035
 sc.view_settings.view_transform='AgX'
 try:sc.view_settings.look='AgX - Medium High Contrast'
 except:pass
 sc.view_settings.exposure=.02
 sc.render.filepath='//自定义渲染/'
 sc['建模参考']='盛安街666号 · 实景影像反推，非测绘成果'
 sc['坐标系']='东 +X、北 +Y、地面 Z=0。米制，原点位于足球场中圈'
 sc['机位说明']='在时间轴点击对应帧切换固定机位。F12 渲染。选中模型按小键盘句点聚焦。'
 for workspace in bpy.data.screens:
  for a in workspace.areas:
   if a.type=='TEXT_EDITOR':a.spaces.active.text=how
   if a.type!='VIEW_3D':continue
   sv=a.spaces.active;sv.clip_start=.22;sv.clip_end=3600
   sv.overlay.show_overlays=False
   sv.shading.type='SOLID';sv.shading.color_type='MATERIAL';sv.shading.light='STUDIO'
   sv.shading.show_cavity=True;sv.shading.cavity_type='BOTH';sv.shading.curvature_ridge_factor=.45;sv.shading.curvature_valley_factor=1.22
   sv.shading.show_shadows=True;sv.shading.show_specular_highlight=False
   r=sv.region_3d;sv.lens=37;r.view_distance=14.
   r.view_rotation=sc.camera.rotation_euler.to_quaternion()
   r.view_location=sc.camera.location+r.view_rotation@Vector((0.,0.,-14.))
   r.view_perspective='PERSP'
 bpy.context.view_layer.update()
 for ob in sc.objects:
  if ob.type in ('CAMERA','LIGHT'):ob.hide_set(True)
 if 'save' in args:
  bpy.context.preferences.filepaths.save_version=0
  bpy.ops.wm.save_as_mainfile(filepath=str(root/flag('save')),compress=True)
 print('Scene ready',len(bpy.data.objects),len(bpy.data.meshes),flush=True)
def render():
 sc=bpy.context.scene
 if 'cpu' not in args:
  try:
   p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX';p.refresh_devices()
   use=False
   for dev in p.devices:
    dev.use=dev.type=='OPTIX';use=use or dev.use
   sc.cycles.device='GPU' if use else 'CPU';print('render device',sc.cycles.device)
  except Exception as ex:print(ex)
 for req in flag('render').split(','):
  frame,name,sz,samps=req.split(':')
  sc.frame_set(int(frame));sc.camera=next(m.camera for m in sc.timeline_markers if m.frame==int(frame))
  print('rendering',sc.camera.name,flush=True)
  sc.render.resolution_x,sc.render.resolution_y=map(int,sz.split('x'))
  sc.cycles.samples=int(samps)
  sc.render.filepath=str((dest if 'final' in args else build)/(name+'.png'))
  if 'transparent' in args:sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA'
  bpy.ops.render.render(write_still=True)
if __name__=='__main__':
 if 'load' not in args:create()
 if 'render' in args:render()
