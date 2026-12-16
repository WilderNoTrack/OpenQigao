extends Node3D

@onready var cam:Camera3D=$Eyes
@onready var env:Environment=$World.environment
@onready var sun:DirectionalLight3D=$Sun
var lighting=preload("res://scripts/daylight.gd").new()
var ground=preload("res://scripts/ground.gd").new()
var route=preload("res://scripts/journey.gd").new()
var hud
var tour:Dictionary
var args:Dictionary={}
var index:=103
var room_id:=-1
var heading:=0.
var pitch:=0.
var velocity:=Vector3.ZERO
var walking:=false
var waiting:=false
var flown:=false
var flight_rate:=6.5
var stride:=1.94
var start_fov:=42.
var free_fov:=58.
var sensitivity:=.00225
var mouse_grab:=false
var quiet:=false
var show_fps:=false
var tests:=false
var test_active:=false
var _snapshot:=false
var _last_notice:=0.
var _ready_to_play:=false
var panel:=0
var user_settings:=ConfigFile.new()
const PREFS="user://navigation.cfg"
const MAX_PITCH=1.568
const EYES=1.59

func v(a:Array)->Vector3:
	return Vector3(a[0],a[1],a[2])

func _ready():
	for arg in OS.get_cmdline_user_args():
		var kv=arg.split("=",true,1)
		args[kv[0]]=kv[1] if kv.size()>1 else ""
	tests=args.has("--capture") or args.has("--test") or args.has("--atlas")
	tour=JSON.parse_string(FileAccess.get_file_as_string("res://data/tour.json"))
	print("Campus loaded ",Time.get_ticks_msec()," ms. ",tour.spots.size()," locations")
	ground.request(self)
	lighting.setup(self,tour.lamps)
	if not tests:user_settings.load(PREFS)
	var gpu=RenderingServer.get_video_adapter_name()
	var basic=gpu.contains("610M") or gpu.contains("UHD Graphics")
	lighting.apply_quality(int(args.get("--q",user_settings.get_value("view","quality",0 if basic else 1))))
	lighting.apply_time(int(args.get("--time",user_settings.get_value("view","time",0))))
	sensitivity=clampf(user_settings.get_value("view","sensitivity",.00225),.00085,.005)
	free_fov=clampf(user_settings.get_value("view","fov",58.),42.,82.)
	show_fps=user_settings.get_value("view","fps",false)
	if not tests:Engine.max_fps=120
	var layer=CanvasLayer.new()
	add_child(layer)
	hud=preload("res://scripts/interface.gd").new()
	layer.add_child(hud)
	hud.setup(self)
	arrive(int(args.get("--spot","103")))
	_ready_to_play=true
	if tests:
		test_active=true
		var runner=preload("res://tools/inspect.gd").new()
		add_child(runner)
		runner.run.call_deferred(self)

func store_setting(key:String,value:Variant):
	user_settings.set_value("view",key,value)
	if not tests:user_settings.save(PREFS)

func _notification(what:int):
	if not _ready_to_play or tests:return
	if what==NOTIFICATION_APPLICATION_FOCUS_OUT:
		release_pointer()
		route.playing=false
		Engine.max_fps=15
	elif what==NOTIFICATION_APPLICATION_FOCUS_IN:
		Engine.max_fps=120

func release_pointer():
	if not tests:Input.mouse_mode=Input.MOUSE_MODE_VISIBLE
	mouse_grab=false
	velocity=Vector3.ZERO

func grab_pointer():
	if panel!=0 or _snapshot or tests:return
	Input.mouse_mode=Input.MOUSE_MODE_CAPTURED
	mouse_grab=true
	hud.hint_time=4.7

func open_panel(id:int):
	release_pointer()
	panel=id
	hud.set_panel(id)

func set_quality(id:int):
	lighting.apply_quality(id)
	store_setting("quality",lighting.tier)
	hud.notice("画质已切至"+lighting.QUALITY[lighting.tier]+"档")

func set_light(id:int):
	lighting.apply_time(id)
	store_setting("time",lighting.hour)
	hud.notice("光照   /   "+lighting.TIMES[lighting.hour])

func fullscreen():
	if tests:return
	var win=get_window()
	win.mode=Window.MODE_WINDOWED if win.mode in [Window.MODE_FULLSCREEN,Window.MODE_EXCLUSIVE_FULLSCREEN] else Window.MODE_FULLSCREEN

func apply_angles():
	pitch=clampf(pitch,-MAX_PITCH,MAX_PITCH)
	heading=wrapf(heading,-PI,PI)
	cam.rotation=Vector3(pitch,heading,0)

func stop_route():
	if not route.active:return
	route.active=false
	route.playing=false
	velocity=Vector3.ZERO
	flown=true
	walking=ground.land(cam.position)
	hud.notice("已接管视角   ·   "+("步行" if walking else "飞行"))

func room_list():
	open_panel(1)
	hud.choose_tab(3)
	if room_id>=0:hud.scroll_page(room_id-3)

func drop_inside(which:int):
	var inventory:Array=lighting.interiors.inventory
	if which<0 or which>=inventory.size():return
	var row:Dictionary=inventory[which]
	move_to(8 if row.kind=="教室" else (109 if int(row.block)==5 else 110))
	room_id=which
	var start:=v(row.walk[1])
	var into:Vector3=v(row.center)
	var view:Vector3
	if row.kind=="教室":
		start=v(row.walk[3])
		view=(v(row.walk[-1])-start).normalized()
	else:
		start=start.lerp(into,.124)
		view=(into-start).normalized()
	cam.position=start+Vector3.UP*EYES
	heading=atan2(-view.x,-view.z)
	pitch=-.104
	apply_angles()
	start_fov=62.
	cam.fov=start_fov
	lighting.update_height()
	if ground.ok:walking=ground.land(cam.position)
	else:waiting=true
	hud.notice("模型房号   "+row.label+"    ·    U 查看全部房间")

func arrive(i:int):
	# Start the new gallery and room views on foot. The overhead views stay in flight.
	move_to(i)
	if i in [8,23,100,101,102,103,104,105,106,109,110,111,112,113,114,115,116]:
		if ground.ok:walking=ground.land(cam.position)
		else:waiting=true

func move_to(i:int):
	room_id=-1
	index=clampi(i,1,tour.spots.size())
	var spot:Array=tour.spots[index-1]
	var d:=v(spot[2]).normalized()
	route.active=false
	waiting=false
	walking=false
	flown=false
	velocity=Vector3.ZERO
	cam.position=v(spot[1])
	heading=atan2(-d.x,-d.z)
	pitch=asin(clampf(d.y,-1.,1.))
	apply_angles()
	if bool(spot[5]):
		cam.position=Vector3(-150,352,-64)
		cam.fov=61.
	else:
		cam.fov=clampf(rad_to_deg(atan(18./float(spot[3])/1.6))*2,25.,87.)
	pitch+=atan(float(spot[4])*3.2*tan(deg_to_rad(cam.fov*.5)))
	apply_angles()
	start_fov=cam.fov
	flight_rate=clampf(maxf(6.5,cam.position.y*.28),6.5,64.)
	lighting.update_height()
	if panel!=0:open_panel(0)
	if hud!=null:hud.notice("")

func go_route(i:int):
	room_id=-1
	open_panel(0)
	walking=false
	waiting=false
	flown=true
	velocity=Vector3.ZERO
	route.start(i,tour.walks[i])
	index=tour.walks[i].frames[0]
	apply_route()
	cam.fov=free_fov
	hud.notice("自动漫游开始    ·    空格暂停，按 WASD 接管")

func apply_route():
	var look:Vector2=route.look()
	heading=look.x
	pitch=look.y
	apply_angles()
	cam.position=route.view_pos()
	lighting.update_height()

func go_point(point:Vector2):
	room_id=-1
	open_panel(0)
	route.active=false
	waiting=false
	velocity=Vector3.ZERO
	walking=false
	flown=true
	cam.position=Vector3(point.x,29.,point.y+9.)
	heading=0.
	pitch=deg_to_rad(-58.)
	apply_angles()
	cam.fov=free_fov
	flight_rate=8.5
	lighting.update_height()
	hud.notice("已飞至选定区域上空    ·    Q 下降，E 上升")

func toggle_walk():
	if route.active:
		stop_route()
		return
	if walking:
		walking=false
		velocity=Vector3.ZERO
		hud.notice("自由飞行    ·    Q 下降，E 上升")
		return
	if not ground.ok:
		waiting=not waiting
		hud.notice("正在准备地面，完成后自动落地" if waiting else "继续飞行")
		return
	waiting=false
	if not ground.land(cam.position):
		hud.notice("这里没有合适的落脚点，请飞到开阔地面上方")
		return
	velocity=Vector3.ZERO
	cam.position=ground.feet+Vector3.UP*EYES
	pitch=clampf(pitch,-.62,.84)
	apply_angles()
	walking=true
	flown=true
	hud.notice("步行    ·    靠近台阶会自动上下楼")

func adjust_speed(factor:float):
	if route.active:
		route.speed=clampf(route.speed*factor,.35,4.0)
		hud.notice("导览速度   %.2f ×"%route.speed)
	elif walking:
		stride=clampf(stride*factor,.5,4.6)
		hud.notice("步行速度   %.1f 米/秒"%stride)
	else:
		flight_rate=clampf(flight_rate*factor,.55,95.)
		hud.notice("飞行速度   %.1f 米/秒"%flight_rate)

func bookmark(restore:bool):
	if restore:
		var pose:Variant=user_settings.get_value("view","point",null)
		if not (pose is Array and pose.size()==5):
			hud.notice("还没有收藏视角    ·    B 保存当前位置")
			return
		move_to(pose[0])
		flown=true
		cam.position=pose[1]
		heading=pose[2]
		pitch=pose[3]
		cam.fov=pose[4]
		start_fov=cam.fov
		apply_angles()
		flight_rate=6.5
		lighting.update_height()
		hud.notice("已回到收藏视角")
	else:
		store_setting("point",[index,cam.position,heading,pitch,cam.fov])
		hud.notice("已收藏当前位置    ·    按 V 返回")

func take_photo():
	if _snapshot:return
	_snapshot=true
	var path=OS.get_system_dir(OS.SYSTEM_DIR_PICTURES).path_join("七高漫游")
	if tests:
		if not args.has("--capture"):
			_snapshot=false
			return
		path=args["--capture"].path_join("photo_check")
	var old=hud.visible
	hud.visible=false
	var err=DirAccess.make_dir_recursive_absolute(path)
	if err==OK:
		await RenderingServer.frame_post_draw
		var stamp=Time.get_datetime_string_from_system(false,true).replace(":","-")
		var photo=get_viewport().get_texture().get_image()
		var label="七高 "+stamp+"-%03d.png"%(Time.get_ticks_msec()%1000)
		err=photo.save_png(path.path_join(label))
	hud.visible=old
	_snapshot=false
	hud.notice(("照片已存到  "+path) if err==OK else "拍照保存失败，请检查图片文件夹")

func _input(event:InputEvent):
	if not _ready_to_play or test_active:return
	if event is InputEventKey and event.pressed and not event.echo:
		var k=event.keycode
		if k==KEY_ESCAPE:
			if panel!=0:open_panel(0)
			elif mouse_grab:release_pointer()
			elif quiet:quiet=false
			elif route.active:stop_route()
			else:open_panel(2)
			get_viewport().set_input_as_handled()
			return
		if panel!=0 and hud.search.has_focus():
			if k==KEY_ENTER or k==KEY_KP_ENTER:
				hud.choose_first()
				get_viewport().set_input_as_handled()
			return
		if k==KEY_M or k==KEY_TAB:
			open_panel(0 if panel==1 else 1)
			get_viewport().set_input_as_handled()
			return
		if k==KEY_F1:
			open_panel(0 if panel==2 else 2)
			return
		if k==KEY_F11:fullscreen()
		if panel!=0:return
		match k:
			KEY_F:toggle_walk()
			KEY_T:set_light((lighting.hour+1)%lighting.TIMES.size())
			KEY_G:set_quality((lighting.tier+1)%lighting.QUALITY.size())
			KEY_F2:take_photo()
			KEY_F3:
				show_fps=not show_fps
				store_setting("fps",show_fps)
			KEY_H:quiet=not quiet
			KEY_B:bookmark(false)
			KEY_V:bookmark(true)
			KEY_R:move_to(2)
			KEY_HOME:
				if room_id>=0:drop_inside(room_id)
				else:arrive(index)
			KEY_L:arrive(103)
			KEY_J:arrive(8)
			KEY_N:arrive(23)
			KEY_U:room_list()
			KEY_PAGEUP:
				if room_id>=0:drop_inside(posmod(room_id-1,lighting.interiors.room_count))
				else:arrive(posmod(index-2,tour.spots.size())+1)
			KEY_PAGEDOWN:
				if room_id>=0:drop_inside((room_id+1)%lighting.interiors.room_count)
				else:arrive(index%tour.spots.size()+1)
			KEY_SPACE:
				if route.active:
					if route.distance>=route.length:route.seek(0.)
					route.playing=not route.playing
			KEY_1,KEY_2,KEY_3,KEY_4,KEY_5,KEY_6,KEY_7,KEY_8,KEY_9,KEY_0:
				move_to([1,2,7,73,22,54,78,80,29,31][k-KEY_0])
	if event is InputEventMouseMotion and mouse_grab and panel==0:
		var motion:Vector2=event.screen_relative*sensitivity
		if Input.is_physical_key_pressed(KEY_Z):motion*=.39
		if route.active:
			route.bias+=Vector2(-motion.x,-motion.y)
			route.bias.y=clampf(route.bias.y,-1.3,1.3)
		else:
			heading-=motion.x
			pitch-=motion.y
			apply_angles()
	if event is InputEventMouseButton and event.pressed:
		if not mouse_grab and hud.handle_click(event):
			get_viewport().set_input_as_handled()
			return
		if panel!=0:return
		match event.button_index:
			MOUSE_BUTTON_LEFT:
				if not mouse_grab:grab_pointer()
			MOUSE_BUTTON_RIGHT:
				if mouse_grab:release_pointer()
			MOUSE_BUTTON_WHEEL_UP:adjust_speed(1.25)
			MOUSE_BUTTON_WHEEL_DOWN:adjust_speed(.8)

func key(code:Key)->float:
	return 1. if Input.is_physical_key_pressed(code) else 0.

func _physics_process(_dt:float):
	if not _ready_to_play:return
	if not ground.ok:
		ground.poll()
		if ground.ok and waiting:
			var is_pose:bool=not flown
			toggle_walk()
			if is_pose:
				flown=false
				hud.notice("")

func _process(dt:float):
	if not _ready_to_play or test_active:return
	if panel!=0 or _snapshot:return
	if not get_window().has_focus():return
	var side:=key(KEY_D)-key(KEY_A)
	var front:=key(KEY_W)-key(KEY_S)
	var rise:=key(KEY_E)-key(KEY_Q)
	var spin:=key(KEY_LEFT)-key(KEY_RIGHT)
	var look:=key(KEY_UP)-key(KEY_DOWN)
	var zoom:=key(KEY_Z)
	var fast:=key(KEY_SHIFT)>0.
	var slow:=key(KEY_CTRL)>0.
	drive(minf(dt,.067),Vector3(side,rise,front),Vector2(spin,look),fast,slow,zoom>0.)

func drive(dt:float,direction:Vector3,turn:Vector2,fast:bool,slow:bool,zoom:bool):
	if route.active and direction.length_squared()>.001:stop_route()
	if route.active:
		route.bias+=turn*dt*1.61
		route.advance(dt)
		apply_route()
	else:
		heading+=turn.x*dt*1.61
		pitch+=turn.y*dt*1.29
		apply_angles()
		if direction.length_squared()>.001:flown=true
		var forward:Vector3=-cam.basis.z
		if walking:
			forward.y=0.
			forward=forward.normalized()
		var request:Vector3=cam.basis.x*direction.x+forward*direction.z
		if not walking:request+=direction.y*Vector3.UP
		request=request.limit_length(1.)
		var speed:float=stride if walking else flight_rate
		if fast:speed*=2.31 if walking else 3.8
		if slow:speed*=.23
		var damp:=20. if walking else 12.
		velocity=velocity.lerp(request*speed,1.-exp(-dt*damp))
		if request.length_squared()<.0001 and velocity.length_squared()<.0009:velocity=Vector3.ZERO
		if walking:
			if velocity.length_squared()>.00001:ground.advance(velocity*dt)
			cam.position=Vector3(ground.feet.x,lerpf(cam.position.y,ground.feet.y+EYES,1.-exp(-dt*16.)),ground.feet.z)
		else:
			cam.position+=velocity*dt
			cam.position=cam.position.clamp(Vector3(-822,-3.36,-815),Vector3(555,985,738))
	var wanted_fov:=free_fov if flown else start_fov
	if zoom:wanted_fov*=.45
	cam.fov=lerpf(cam.fov,wanted_fov,1.-exp(-dt*7.2))
	lighting.update_height()
