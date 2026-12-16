extends Node3D

var life=preload("res://scripts/life.gd").new()
var lighting=preload("res://scripts/daylight.gd").new()
@onready var cam:Camera3D=$Eyes
@onready var sun:DirectionalLight3D=$Sun
@onready var env:Environment=$World.environment
var optics:=CameraAttributesPractical.new()
var args:Dictionary={}
var scene:Dictionary
var scripts:Array
var dim:Vector2i
var folder:String
var pilot:bool
var before:int
var medium:bool
var actual_samples:=1
var host:StreamPeerTCP
var root_label:String

func v(a:Array)->Vector3:
	return Vector3(a[0],a[1],a[2])

func _ready()->void:
	for s in OS.get_cmdline_user_args():
		var a=s.split("=",true,1)
		args[a[0]]=a[1] if a.size()>1 else ""
	dim=Vector2i(int(args.get("w","1024")),int(args.get("h","576")))
	pilot=not args.has("port")
	medium=dim.x<=1440 and not args.has("hq")
	actual_samples=int(args.get("s","1"))
	scene=JSON.parse_string(FileAccess.get_file_as_string("res://data/tour.json"))
	scripts=JSON.parse_string(FileAccess.get_file_as_string("res://path.json"))
	get_window().borderless=true
	get_window().size=dim
	get_window().position=Vector2i(-4900,-2700)
	folder=args.get("dir","user://frames")
	DirAccess.make_dir_recursive_absolute(folder)
	add_child(life)
	lighting.setup(self,scene.lamps)
	lighting.apply_quality(1 if medium else 2)
	args["--full-detail"]=""
	for node in lighting.near_list:node.visibility_range_end=0.
	for node in lighting.far_list:node.visible=false
	env.ssil_enabled=true
	env.ssr_enabled=true
	env.ssr_max_steps=106
	env.ssr_depth_tolerance=.17
	env.ssao_radius=1.45
	env.ssao_intensity=2.95
	env.ssao_power=1.44
	env.ssao_light_affect=.21
	env.ssil_intensity=.83
	env.ssil_radius=3.46
	env.ssil_sharpness=.92
	get_viewport().screen_space_aa=Viewport.SCREEN_SPACE_AA_SMAA
	cam.attributes=optics
	before=Time.get_ticks_msec()
	run.call_deferred()

func switch(shot:Dictionary):
	life.prepare(shot)
	if has_node("AcrossStreet"):$AcrossStreet.visible=shot.name=="aerial"
	if shot.name=="aerial" and not has_node("AcrossStreet"):
		var outskirts=preload("res://scripts/district.gd").new()
		outskirts.name="AcrossStreet"
		add_child(outskirts)
		outskirts.build(lighting)
	lighting.apply_time(int(shot.sun))
	var flags:Dictionary=shot.extras
	root_label="%02d_"%int(shot.index)+str(shot.name)
	cam.near=.027 if shot.name in ["lesson","bounce","pond"] else .072
	if shot.name in ["air","aerial"]:cam.near=.29
	if shot.name in ["arrival","pond"]:
		sun.rotation_degrees=Vector3(-21.,63.,0.)
		sun.light_energy=3.76
		env.tonemap_exposure=.98
		env.ambient_light_energy=.72
		lighting.sky_material.set_shader_parameter("cloud_cover",.675)
		lighting.sky_material.set_shader_parameter("horizon",Vector3(1.15,.986,.826))
		lighting.sky_material.set_shader_parameter("zenith",Vector3(.13,.32,.63))
		lighting.sky_material.set_shader_parameter("towards_sun",sun.transform.basis.z)
	if shot.name=="coda" or shot.name=="lamps":
		lighting.sky_material.set_shader_parameter("horizon",Vector3(.96,.486,.32))
		lighting.sky_material.set_shader_parameter("zenith",Vector3(.04,.113,.32))
		lighting.sky_material.set_shader_parameter("clouds",Vector3(.68,.344,.29))
		lighting.sky_material.set_shader_parameter("cloud_cover",.65)
		sun.light_color=Color("ffb879")
		sun.light_energy=.72
		sun.rotation_degrees=Vector3(-7.,-59.,0.)
		env.fog_light_color=Color("ae8999")
		env.ambient_light_energy=.7
		env.tonemap_exposure=1.26
		env.glow_bloom=.018
	# A short, non-accumulating frustum of participating dust catches the sunlight.
	env.volumetric_fog_enabled=shot.name in ["pond","arrival","college","gallery","trees","shop1","shop2","waters","dorms","coda"]
	if env.volumetric_fog_enabled:
		env.volumetric_fog_temporal_reprojection_enabled=false
		env.volumetric_fog_length=47.
		env.volumetric_fog_detail_spread=2.5
		env.volumetric_fog_density=.00185
		env.volumetric_fog_sky_affect=.032
		env.volumetric_fog_anisotropy=.62
		env.volumetric_fog_albedo=Color("f6dfbe")
		env.volumetric_fog_ambient_inject=.11
		sun.light_volumetric_fog_energy=1.3
		for lamp in lighting.lamps:lamp.light_volumetric_fog_energy=.094
	if shot.name=="pond":
		sun.rotation_degrees=Vector3(-19.,-61.,0.)
		sun.light_color=Color("ffdb9e")
		sun.light_energy=4.44
		env.volumetric_fog_density=.0062
		env.volumetric_fog_length=20.
		env.glow_bloom=.024
		env.glow_intensity=.53
	if shot.name=="trees":
		sun.rotation_degrees=Vector3(-13.,75.,0.)
		sun.light_color=Color("ffca7b")
		sun.light_energy=5.54
		env.volumetric_fog_density=.0041
		env.volumetric_fog_length=58.
		env.volumetric_fog_anisotropy=.55
		env.glow_bloom=.016
		env.glow_intensity=.55
	if shot.name=="waters":
		sun.rotation_degrees=Vector3(-17.,-43.,0.)
		env.volumetric_fog_density=.0038
	if shot.name=="lesson":
		env.ambient_light_energy=.65
		env.tonemap_exposure=.73
		env.glow_intensity=.4
	if shot.name=="library":
		env.ambient_light_energy=.71
		env.tonemap_exposure=.84
		env.glow_intensity=.43
	if shot.sun==0 and shot.name not in ["lesson","library","bounce","hall"]:
		lighting.sky_material.set_shader_parameter("cloud_cover",.745)
		lighting.sky_material.set_shader_parameter("zenith",Vector3(.058,.272,.67))
		env.tonemap_exposure=.788
		env.glow_intensity=.405
	if shot.name=="air":
		sun.rotation_degrees=Vector3(-26.,-22.,.0)
		sun.light_color=Color("ffe0a1")
		env.tonemap_exposure=.86
	if shot.name=="coda" or shot.name=="lamps":
		env.tonemap_exposure=1.13
		env.ambient_light_energy=.57
		sun.light_energy=.397
		sun.light_color=Color("ffad75")
		lighting.sky_material.set_shader_parameter("horizon",Vector3(.73,.38,.36))
		lighting.sky_material.set_shader_parameter("zenith",Vector3(.018,.069,.218))
		env.glow_hdr_threshold=1.32
	else:env.glow_hdr_threshold=1.58
	lighting.sky_material.set_shader_parameter("towards_sun",sun.transform.basis.z)
	env.adjustment_saturation*=.966
	env.adjustment_contrast*=.992
	sun.light_angular_distance=.48 if medium else .64
	sun.directional_shadow_max_distance=float(flags.get("shade",129.))
	sun.directional_shadow_split_1=.081
	sun.directional_shadow_split_2=.237
	sun.directional_shadow_split_3=.49
	if shot.name in ["air","aerial"]:
		sun.directional_shadow_split_1=.18
		sun.directional_shadow_split_2=.369
		sun.directional_shadow_split_3=.64
	env.fog_density=flags.get("fog",lighting.density)
	if shot.name=="aerial":
		env.tonemap_exposure=.78
		env.fog_density=.00023
		env.ambient_light_energy=.713
		env.adjustment_contrast=1.186
		env.adjustment_saturation=1.074
		env.glow_intensity=.226
		env.fog_light_color=Color("c6d4dc")
		sun.rotation_degrees=Vector3(-55.,71.,0.)
		sun.light_energy=2.87
		sun.shadow_bias=.139 if not args.has("flat") else .024
		sun.shadow_normal_bias=1.5
		sun.shadow_enabled=not args.has("flat")
		cam.near=1.65
	for mat in lighting.scene_materials:
		mat.set_shader_parameter("drone_view",shot.name=="aerial")
		mat.set_shader_parameter("evening",1.015 if shot.sun==2 else 0.)
		mat.set_shader_parameter("breeze",.76 if shot.sun==1 else .92)

func place(shot:Dictionary,frame:Array):
	life.pose(shot,frame[9])
	cam.position=v(frame)
	var heading:=Vector3(frame[3],frame[4],frame[5]).normalized()
	cam.basis=Basis.looking_at(heading,Vector3.UP).rotated(heading,deg_to_rad(frame[8]))
	cam.fov=rad_to_deg(2.*atan(10.125/float(frame[6])))
	# A rotated grid complements MSAA for thin wires, lettering and foliage.
	if args.has("shift") and actual_samples==4:
		var offsets=[Vector2(.125,.375),Vector2(-.375,.125),Vector2(.375,-.125),Vector2(-.125,-.375)]
		var sub:int=clampi(roundi((fposmod(float(frame[9])*60.,1.)-.5)/.1275+1.5),0,3)
		var a:Vector2=offsets[sub]*(15.4/(float(frame[6])*dim.y))
		cam.basis=cam.basis*Basis(Vector3.UP,a.x)*Basis(Vector3.RIGHT,a.y)
	var focus:float=frame[7]
	var amount:float=shot.extras.get("dof",.092)
	optics.dof_blur_near_enabled=focus>0.
	optics.dof_blur_far_enabled=focus>0.
	optics.dof_blur_amount=amount*(.82 if shot.name=="lesson" else .54)
	if focus>0.:
		optics.dof_blur_near_distance=focus*.73
		optics.dof_blur_near_transition=maxf(.22,focus*.86)
		optics.dof_blur_far_distance=focus*1.35
		optics.dof_blur_far_transition=maxf(1.5,focus*3.3)
	for mat in lighting.scene_materials:mat.set_shader_parameter("second",frame[9])

func run():
	if not pilot:
		host=StreamPeerTCP.new()
		host.connect_to_host("127.0.0.1",int(args["port"]))
		for i in 100:
			host.poll()
			if host.get_status()==StreamPeerTCP.STATUS_CONNECTED:break
			await get_tree().process_frame
		if host.get_status()!=StreamPeerTCP.STATUS_CONNECTED:
			print("Receiver unavailable")
			get_tree().quit(5)
			return
	for shot in scripts:
		switch(shot)
		place(shot,shot.seq[0])
		for f in (7 if medium else 15):await RenderingServer.frame_post_draw
		var lap=Time.get_ticks_msec()
		for i in shot.seq.size():
			place(shot,shot.seq[i])
			await RenderingServer.frame_post_draw
			if pilot:
				for q in int(args.get("settle","2")):await RenderingServer.frame_post_draw
			var img:=get_viewport().get_texture().get_image()
			if img.get_size()!=dim:
				print("Wrong render size ",img.get_size())
				get_tree().quit(2)
				return
			img.convert(Image.FORMAT_RGB8)
			if pilot:
				img.save_jpg(folder.path_join(root_label+"_%03d.jpg"%i),.973)
			else:
				if host.put_data(img.get_data())!=OK:
					print("Frame transfer failed ",i)
					get_tree().quit(5)
					return
			if i%96==95:print("Pass ",root_label," frame ",i+1," elapsed ",Time.get_ticks_msec()-lap)
		print("Printed ",root_label," ",shot.seq.size()," frames in ",Time.get_ticks_msec()-lap," ms")
	if not pilot:host.disconnect_from_host()
	print("DONE ",Time.get_ticks_msec()-before," ms")
	get_tree().quit()
