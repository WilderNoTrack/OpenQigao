extends RefCounted

# All limits are in metres. Mesh detail, light budgets, shadows and screen effects scale together.
const QUALITY = ["流畅", "均衡", "精细"]
const TIMES = ["晴昼", "斜阳", "蓝调", "清晨"]
var interiors=preload("res://scripts/rooms.gd").new()
var tier:=1
var hour:=0
var root:Node3D
var env:Environment
var sun:DirectionalLight3D
var vp:Viewport
var cam:Camera3D
var sky_material:ShaderMaterial
var lamps:Array[OmniLight3D]=[]
var lamp_base:Array[float]=[]
var density:=.00043
var altitude:=-100.0
var distant:=false
var scene_materials:Array[ShaderMaterial]=[]
var near_list:Array
var far_list:Array

func setup(node:Node3D,info:Array):
	root=node
	interiors.setup(node)
	vp=node.get_viewport()
	env=node.get_node("World").environment
	sun=node.get_node("Sun")
	cam=node.get_node("Eyes")
	sky_material=env.sky.sky_material
	for name in ["campus","glass","water"]:
		scene_materials.append(load("res://data/"+name+".tres"))
	near_list=node.get_tree().get_nodes_in_group("near_trees")
	far_list=node.get_tree().get_nodes_in_group("far_trees")
	for entry in info:
		var pos:Vector3=root.v(entry[0])
		var power:float=entry[1]
		var size:float=entry[2]
		var c=entry[3]
		var label:String=entry[4]
		# Ambient fill in the original Blender scene is provided by the sky in real time.
		if "散射" in label or "反射" in label or "补光" in label or size>10.:continue
		var lamp:=OmniLight3D.new()
		lamp.name=label
		lamp.position=pos+root.v(entry[5])*.36
		lamp.light_color=Color(c[0],c[1],c[2])
		lamp.omni_range=clampf(size*1.4+1.45,3.25,12.)
		lamp.omni_attenuation=.82
		lamp.light_specular=.015
		lamp.light_size=0.
		lamp.light_bake_mode=Light3D.BAKE_DISABLED
		lamp.distance_fade_enabled=true
		lamp.distance_fade_begin=28.
		lamp.distance_fade_length=13.
		lamp.shadow_enabled=false
		lamps.append(lamp)
		lamp_base.append(clampf(.0075*power,.27,5.8))
		node.get_node("Lights").add_child(lamp,true)
	print("Paired LOD ",near_list.size()," / ",far_list.size(),", local lights ",lamps.size())

func apply_quality(id:int):
	tier=clampi(id,0,2)
	var rich:=tier==2
	var fast:=tier==0
	var r:float=[41.,88.,114.][tier]
	for n in near_list:n.visibility_range_end=r
	for n in far_list:n.visibility_range_begin=r
	RenderingServer.directional_shadow_atlas_set_size([2048,4096,8192][tier],false)
	RenderingServer.directional_soft_shadow_filter_set_quality([RenderingServer.SHADOW_QUALITY_SOFT_LOW,RenderingServer.SHADOW_QUALITY_SOFT_MEDIUM,RenderingServer.SHADOW_QUALITY_SOFT_HIGH][tier])
	RenderingServer.environment_set_ssao_quality([RenderingServer.ENV_SSAO_QUALITY_LOW,RenderingServer.ENV_SSAO_QUALITY_MEDIUM,RenderingServer.ENV_SSAO_QUALITY_HIGH][tier],not rich,.6,2,62.,132.)
	sun.light_angular_distance=[0.,.36,.49][tier]
	sun.directional_shadow_blend_splits=not fast
	sun.shadow_normal_bias=[1.,.68,.55][tier]
	sun.shadow_bias=[.032,.026,.021][tier]
	sun.shadow_blur=[1.,1.06,1.25][tier]
	env.ssao_enabled=not fast
	env.ssil_enabled=rich
	env.ssr_enabled=rich
	env.ssr_max_steps=80
	env.ssr_depth_tolerance=.2
	env.ssr_fade_in=.095
	env.ssr_fade_out=1.6
	env.glow_enabled=not fast
	vp.msaa_3d=Viewport.MSAA_DISABLED
	vp.scaling_3d_scale=1.0
	vp.use_taa=false
	vp.screen_space_aa=Viewport.SCREEN_SPACE_AA_DISABLED
	if fast:
		vp.scaling_3d_mode=Viewport.SCALING_3D_MODE_FSR2
		vp.scaling_3d_scale=.73
		vp.fsr_sharpness=.34
	else:
		vp.scaling_3d_mode=Viewport.SCALING_3D_MODE_BILINEAR
		vp.msaa_3d=Viewport.MSAA_4X if rich else Viewport.MSAA_2X
		vp.screen_space_aa=Viewport.SCREEN_SPACE_AA_SMAA
	for lamp in lamps:
		lamp.distance_fade_begin=[16.,30.,48.][tier]
	altitude=-100.
	update_height()

func apply_time(id:int):
	hour=posmod(id,TIMES.size())
	var h=hour
	var pitch:float=[49.,19.,8.,28.][h]
	var azimuth:float=[37.,-61.,-86.,82.][h]
	sun.rotation_degrees=Vector3(-pitch,azimuth,0.)
	sun.light_energy=[2.88,3.63,.19,3.6][h]
	sun.light_color=[Color("fff3dd"),Color("ffbf79"),Color("f4b0bb"),Color("ffe1ad")][h]
	env.ambient_light_energy=[.78,.67,.52,.85][h]
	env.ambient_light_sky_contribution=.81
	env.ambient_light_color=[Color("ccd6e6"),Color("c3c2d9"),Color("8a94cc"),Color("e5e9f2")][h]
	env.tonemap_exposure=[.805,.96,1.33,.89][h]
	env.adjustment_contrast=[1.153,1.143,1.14,1.127][h]
	env.adjustment_saturation=[1.03,1.055,1.095,1.04][h]
	env.glow_intensity=[.29,.42,.67,.39][h]
	env.glow_bloom=[.003,.009,.028,.021][h]
	env.fog_light_color=[Color("c2d7f0"),Color("f1c292"),Color("667da2"),Color("f0e2d4")][h]
	density=[.00042,.00092,.00154,.00166][h]
	sky_material.set_shader_parameter("towards_sun",sun.transform.basis.z)
	sky_material.set_shader_parameter("horizon",[Vector3(.76,.94,1.14),Vector3(1.29,.75,.46),Vector3(.45,.32,.47),Vector3(1.22,1.14,1.03)][h])
	sky_material.set_shader_parameter("zenith",[Vector3(.085,.32,.81),Vector3(.124,.29,.62),Vector3(.028,.054,.19),Vector3(.24,.54,.89)][h])
	sky_material.set_shader_parameter("lower",[Vector3(.28,.26,.22),Vector3(.27,.19,.14),Vector3(.041,.048,.092),Vector3(.44,.39,.36)][h])
	sky_material.set_shader_parameter("clouds",[Vector3(1.36,1.4,1.5),Vector3(1.43,.86,.57),Vector3(.27,.21,.38),Vector3(1.54,1.51,1.47)][h])
	sky_material.set_shader_parameter("sun_tint",[Vector3(1.,.91,.68),Vector3(1.,.66,.29),Vector3(.35,.14,.12),Vector3(1.,.75,.58)][h])
	sky_material.set_shader_parameter("cloud_cover",[.709,.67,.645,.60][h])
	for m in scene_materials:
		m.set_shader_parameter("lightbox_energy",[2.1,2.62,3.12,1.68][h])
	scene_materials[0].set_shader_parameter("window_brightness",[1.0,.73,.23,.895][h])
	for i in lamps.size():
		lamps[i].light_energy=lamp_base[i]*[1.25,1.45,1.59,1.24][h]
	altitude=-100.
	update_height()

func update_height():
	interiors.sync(cam.position,tier,hour,altitude<0.)
	var h:=maxf(0.,cam.position.y)
	if absf(altitude-h)<1.:return
	altitude=h
	var overview:bool=(h>=(108. if distant else 119.)) and not root.args.has("--full-detail")
	if overview!=distant:
		root.get_node("Overview").visible=overview
		root.get_node("Grounds").visible=not overview
		distant=overview
	var a:=smoothstep(24.,145.,h)
	var base:float=[85.,135.,172.][tier]
	sun.directional_shadow_max_distance=maxf(base,h*2.32+50.)
	sun.directional_shadow_split_3=lerpf(.49,.826,a)
	sun.directional_shadow_split_2=lerpf(.227,.629,a)
	sun.directional_shadow_split_1=lerpf(.076,.377,a)
	env.fog_density=density/(1.+maxf(0.,h-18.)*.014)
	cam.near=clampf(h*.003,.057,1.8)
