extends Control

const ICON=preload("res://ui/campus.svg")
const COVER=preload("res://ui/welcome.png")
const SCENE="res://main.tscn"
const WALK="res://data/walk.scn"
var f:SystemFont
var title:SystemFont
var amount:=0.
var goal:=.025
var age:=0.
var loaded:=false
var problem:=false
var stage:="准备校园场景"
var terrain:PackedScene
var physics:PackedScene

func _ready():
	f=SystemFont.new()
	f.font_names=PackedStringArray(["Microsoft YaHei UI","Microsoft YaHei","Noto Sans CJK SC","PingFang SC"])
	title=f.duplicate()
	title.font_weight=700
	get_window().min_size=Vector2i(880,540)
	for path in [SCENE,WALK]:
		if ResourceLoader.load_threaded_request(path,"PackedScene")!=OK:
			problem=true
	queue_redraw()

func _draw():
	var scale_cover:=maxf(size.x/COVER.get_width(),size.y/COVER.get_height())
	var extent:=COVER.get_size()*scale_cover
	draw_texture_rect(COVER,Rect2((size-extent)*.5,extent),false,Color(.73,.76,.78))
	draw_rect(Rect2(Vector2.ZERO,size),Color("10232756"))
	var h:=230.
	var y=size.y-h
	draw_rect(Rect2(0,y,size.x,h),Color("0d1c21f4"))
	draw_texture_rect(ICON,Rect2(73,y+44,80,80),false)
	draw_string(title,Vector2(181,y+84),"七高漫游",HORIZONTAL_ALIGNMENT_LEFT,-1,39,Color("fff5da"))
	draw_string(f,Vector2(184,y+121),"成都七中高新校区     /     盛安街 666 号",HORIZONTAL_ALIGNMENT_LEFT,-1,19,Color("b8cbca"))
	draw_string(f,Vector2(73,y+108),("场景读取失败，请确认资源包和程序放在一起。" if problem else stage),HORIZONTAL_ALIGNMENT_RIGHT,size.x-146,19,Color("c2eedb"))
	draw_rect(Rect2(76,y+162,size.x-152,4),Color("36494b"))
	draw_rect(Rect2(76,y+162,(size.x-152)*amount,4),Color("abefd2"))

func _process(dt:float):
	if problem or loaded:return
	age+=dt
	var a=[]
	var b=[]
	var sa=ResourceLoader.load_threaded_get_status(SCENE,a)
	var sb=ResourceLoader.load_threaded_get_status(WALK,b)
	if sa==ResourceLoader.THREAD_LOAD_FAILED or sb==ResourceLoader.THREAD_LOAD_FAILED:
		problem=true
		queue_redraw()
		return
	goal=maxf(goal,.12+.50*(a[0] if a else 0.)+.32*(b[0] if b else 0.))
	goal=maxf(goal,.56*(1.-exp(-age*.79)))
	amount=lerpf(amount,goal,1.-exp(-dt*7.))
	if sa==ResourceLoader.THREAD_LOAD_LOADED and sb==ResourceLoader.THREAD_LOAD_LOADED:
		stage="准备进入明德楼前广场"
		amount=1.
		loaded=true
		terrain=ResourceLoader.load_threaded_get(SCENE)
		physics=ResourceLoader.load_threaded_get(WALK)
		get_tree().set_meta("ground_cache",physics)
		queue_redraw()
		await RenderingServer.frame_post_draw
		enter.call_deferred()
		return
	elif sb==ResourceLoader.THREAD_LOAD_LOADED:stage="加载建筑与光影"
	elif sa==ResourceLoader.THREAD_LOAD_LOADED:stage="准备步行地面"
	queue_redraw()

func enter():
	get_tree().change_scene_to_packed(terrain)
