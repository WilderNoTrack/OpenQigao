extends Node

## Opt-in rendering tests used for both the editor build and packaged Windows game.
## Does not capture the desktop, send OS keyboard input or change saved user options.
var root
var out:String
var prefix:String
var failed:=0

func run(node):
	root=node
	var args=root.args
	out=args.get("--capture","user://testing")
	prefix=str(args.get("--tag","view")).get_file().validate_filename()
	DirAccess.make_dir_recursive_absolute(out)
	var before=Time.get_ticks_msec()
	for i in 360:
		await get_tree().process_frame
		if root.ground.ok:break
	print("Ready ",Time.get_ticks_msec()," ms, waited ",Time.get_ticks_msec()-before," ms, size ",get_viewport().get_texture().get_size())
	check(root.ground.ok,"physics")
	await stable(14)
	if args.has("--size"):
		var dim=args["--size"].split("x")
		var win:=get_window()
		win.borderless=true
		win.size=Vector2i(int(dim[0]),int(dim[1]))
		await stable(10)
	var view=get_viewport()
	print("ACTUAL OUTPUT ",view.get_texture().get_image().get_size(),"  viewport ",view.get_visible_rect().size," window ",get_window().size," HUD ",root.hud.size)
	if args.has("--ui"):await interface_check()
	if args.has("--shots"):await shots()
	if args.has("--bench"):await benchmark()
	if args.has("--locations"):await locations()
	if args.has("--atlas"):await make_atlas()
	if args.has("--extra"):await review()
	print("FINISH errors ",failed)
	get_tree().quit(1 if failed else 0)

func check(ok:bool,msg:String):
	if not ok:
		print("FAIL ", msg)
		failed+=1

func stable(count:int):
	for i in count:await RenderingServer.frame_post_draw

func image(label:String):
	var photo:=get_viewport().get_texture().get_image()
	var err=photo.save_png(out.path_join(prefix+"_"+label+".png"))
	check(err==OK,"image "+label)

func feed(event:InputEvent):
	root.test_active=false
	root._input(event)
	root.test_active=true

func press(code:Key):
	var input=InputEventKey.new()
	input.keycode=code
	input.physical_keycode=code
	input.pressed=true
	feed(input)

func click(x:float,y:float):
	var e=InputEventMouseButton.new()
	e.position=Vector2(x,y)
	e.pressed=true
	e.button_index=MOUSE_BUTTON_LEFT
	feed(e)

func interface_check():
	var center:Vector2=root.hud.size*.5
	var x=center.x-728.
	var y=center.y-425.
	image("launch")
	press(KEY_M)
	await stable(5)
	image("map")
	check(root.panel==1 and root.hud.hit_list.size()==22,"open map")
	click(x+875+196,y+44)
	await stable(3)
	check(root.hud.hit_list.size()==99,"all 99 spots")
	root.hud.search.grab_focus()
	root.hud.search.text="宿舍"
	root.hud.update_query("宿舍")
	await stable(4)
	image("query")
	check(root.hud.hit_list.size()>=4,"search")
	press(KEY_ENTER)
	await stable(4)
	check(root.index==22 and root.panel==0,"search and go")
	press(KEY_F1)
	await stable(3)
	image("help")
	press(KEY_ESCAPE)
	press(KEY_M)
	await stable(4)
	click(x+875+381,y+43)
	await stable(3)
	image("routes")
	check(root.hud.hit_list.size()==14 and root.hud.tab==2,"route tab")
	click(x+875+111,y+187)
	await stable(3)
	check(root.route.active,"start route")
	for i in 186:root.drive(1./60.,Vector3.ZERO,Vector2.ZERO,false,false,false)
	await stable(5)
	image("tour")
	press(KEY_SPACE)
	check(not root.route.playing,"pause")
	press(KEY_SPACE)
	check(root.route.playing,"resume")
	root.drive(1./60.,Vector3(0.,0.,1.),Vector2.ZERO,false,false,false)
	check(not root.route.active,"manual override")
	press(KEY_R)
	press(KEY_F)
	check(root.walking,"walk")
	var p:Vector3=root.cam.position
	for i in 120:root.drive(1./60.,Vector3(0.,0.,1.),Vector2.ZERO,false,false,false)
	check(root.cam.position.distance_to(p)>2.8,"walk forward")
	press(KEY_F)
	check(not root.walking,"fly")
	var alt:float=root.cam.position.y
	for i in 120:root.drive(1./60.,Vector3(0.,1.,0.),Vector2(1.,.1),true,false,false)
	check(root.cam.position.y>alt+25. and absf(root.heading)>.15,"fly and turn")
	press(KEY_M)
	await stable(4)
	click(x+30+(-246.+384.)*816./468.,y+88+(-132.+259.)*680./390.)
	await stable(3)
	check(root.index==78 and root.panel==0,"map pin")
	press(KEY_3)
	check(root.index==73,"teleport")
	press(KEY_6)
	press(KEY_T)
	await stable(8)
	image("shop")
	press(KEY_H)
	check(root.quiet,"hide hud")
	press(KEY_H)
	press(KEY_F3)
	press(KEY_G)
	await stable(5)
	image("quality")
	press(KEY_B)
	var old:Vector3=root.cam.position
	press(KEY_R)
	press(KEY_V)
	check(root.cam.position.distance_to(old)<.01,"bookmark")
	var rot:float=root.heading
	var motion:=InputEventMouseMotion.new()
	motion.screen_relative=Vector2(176.,-99.)
	root.mouse_grab=true
	feed(motion)
	check(absf(root.heading-rot)>.1,"mouse relative direction")
	press(KEY_ESCAPE)
	check(not root.mouse_grab,"escape")
	press(KEY_F2)
	await stable(4)
	var folder=out.path_join("photo_check")
	check(not root._snapshot and DirAccess.dir_exists_absolute(folder) and not DirAccess.get_files_at(folder).is_empty(),"save photo")
	press(KEY_R)
	press(KEY_T)
	press(KEY_T)
	press(KEY_T)
	press(KEY_G)
	press(KEY_G)
	root.show_fps=false
	print("CONTROL TEST errors ",failed)

func shots():
	root.open_panel(0)
	root.quiet=not root.args.has("--show-hud")
	for spot in root.args["--shots"].split(","):
		root.move_to(int(spot))
		await stable(14)
		var start=Time.get_ticks_usec()
		await stable(26)
		var delta=Time.get_ticks_usec()-start
		image("%02d"%root.index)
		print("VIEW ",root.index," fps ",snappedf(26000000./delta,.1)," calls ",RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME)," tris ",RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME))

func locations():
	root.quiet=true
	var canvas:=Image.create(1800,1188,false,Image.FORMAT_RGB8)
	for i in range(1,100):
		root.move_to(i)
		await stable(6)
		var piece:=get_viewport().get_texture().get_image()
		var w:=piece.get_width()
		var h:=mini(piece.get_height(),roundi(float(w)*.54))
		piece=piece.get_region(Rect2i(0,(piece.get_height()-h)/2,w,h))
		piece.resize(200,108,Image.INTERPOLATE_LANCZOS)
		piece.convert(Image.FORMAT_RGB8)
		canvas.blit_rect(piece,Rect2i(0,0,200,108),Vector2i((i-1)%9,(i-1)/9)*Vector2i(200,108))
	canvas.save_png(out.path_join(prefix+"_spots.png"))
	for id in root.tour.walks.size():
		root.go_route(id)
		for i in 151:
			root.route.advance(root.route.length/1.86/150.)
			root.apply_route()
			check(root.cam.position.is_finite() and root.cam.basis.is_finite(),"smooth turn "+str(id))
			if i%30==0:await stable(2)
		check(root.route.distance>=root.route.length-.001,"route "+str(id))
	print("99 spots, 14 route endings validated, ",failed," errors")

func benchmark():
	root.open_panel(0)
	root.quiet=false
	root.show_fps=true
	root.mouse_grab=true
	root.hud.hint_time=0.
	var frames:=int(root.args.get("--frames","240"))
	for mode in root.args["--bench"].split(","):
		root.set_quality(int(mode))
		root.lighting.apply_time(0)
		var total:Array[float]=[]
		for i in [2,31,76,78,7,1]:
			root.move_to(i)
			if i in [2,31,76,78]:root.toggle_walk()
			await stable(36)
			var points:Array[float]=[]
			var t:=Time.get_ticks_usec()
			for j in frames:
				var u:=float(j)/frames
				var rate:=1.5/frames
				root.drive(rate,Vector3(.22*sin(TAU*u),0.,1.),Vector2(.5*cos(TAU*u),.16*sin(TAU*u)),false,false,false)
				await RenderingServer.frame_post_draw
				var now:=Time.get_ticks_usec()
				points.append((now-t)*.001)
				t=now
			report(mode+"_"+str(i),points)
			total.append_array(points)
		report(mode+"_all",total)
		print("VRAM MiB ",snappedf(RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_VIDEO_MEM_USED)/1048576.,.1))
	root.mouse_grab=false

func report(label:String,times:Array[float]):
	times.sort()
	var mean:float=times.reduce(func(a,b):return a+b,0.)/times.size()
	var tail=times[floori(times.size()*.99)]
	print("BENCH ",label," n=",times.size()," fps=",snappedf(1000./mean,.1)," P99_ms=",snappedf(tail,.1)," 1pct_fps=",snappedf(1000./tail,.1))

func make_atlas():
	root.quiet=true
	var atlas_path:String=root.args["--atlas"]
	root.cam.position=Vector3(-150,325,-64)
	root.cam.rotation=Vector3(-PI*.5,0,0)
	root.cam.projection=Camera3D.PROJECTION_ORTHOGONAL
	root.cam.keep_aspect=Camera3D.KEEP_HEIGHT
	root.cam.size=390.
	root.lighting.update_height()
	root.env.fog_enabled=false
	for f in 24:await RenderingServer.frame_post_draw
	var bird=get_viewport().get_texture().get_image()
	print("map ",bird.get_size()," ",error_string(bird.save_png(atlas_path.path_join("map.png"))))
	root.env.fog_enabled=true
	root.cam.projection=Camera3D.PROJECTION_PERSPECTIVE
	var collection:=Image.create(1800,1188,false,Image.FORMAT_RGB8)
	var tile:=Vector2i(200,108)
	for i in range(1,100):
		root.move_to(i)
		for j in 7:await RenderingServer.frame_post_draw
		var piece:Image=bird.duplicate() if i==33 else get_viewport().get_texture().get_image()
		var w:=piece.get_width()
		var h:=roundi(float(w)*tile.y/tile.x)
		piece=piece.get_region(Rect2i(0,(piece.get_height()-h)/2,w,h))
		piece.resize(tile.x,tile.y,Image.INTERPOLATE_LANCZOS)
		piece.convert(Image.FORMAT_RGB8)
		var cell:=Vector2i((i-1)%9,(i-1)/9)
		collection.blit_rect(piece,Rect2i(Vector2i.ZERO,tile),cell*tile)
		if i%10==0:print("thumb ",i)
	print("Atlas ",error_string(collection.save_png(atlas_path.path_join("previews.png"))))
	get_tree().quit()


func review():
	root.quiet=true
	root.open_panel(0)
	var items=[[2,0],[1,0],[29,0],[7,1],[31,1],[78,1],[78,0],[80,2],[54,0],[22,0],[73,0],[75,0],[81,0],[76,1],[91,0],[94,0],[8,0],[3,0],[90,0]]
	for it in items:
		root.lighting.apply_time(it[1])
		root.move_to(it[0])
		await stable(21)
		image("%02d_t%d"%it)
	root.quiet=false
	root.show_fps=false
	root.mouse_grab=false
	root.move_to(2)
	root.lighting.apply_time(0)
	await stable(16)
	image("start")
	root.open_panel(1)
	await stable(6)
	image("directory")
	root.open_panel(0)
	root.go_route(7)
	root.route.seek(.44)
	root.apply_route()
	root.hud.notice("")
	await stable(12)
	image("guide")
