extends Control

# Immediate-mode vector HUD. The map, icons and all thumbnails are local resources.
const MAP=preload("res://ui/map.png")
const PREV=preload("res://ui/previews.png")
const UNITS=preload("res://ui/rooms.webp")
const ICON=preload("res://ui/campus.svg")
const DARK=Color("101d22f2")
const SHADE=Color("101c21db")
const CARD=Color("23343a")
const EDGE=Color("ffffff24")
const MUTED=Color("b0c4c6")
const IVORY=Color("fff7e5")
const MINT=Color("a8e6cf")
const COPPER=Color("c86b4a")
const BEIGE=Color("f6deb6")
const PINS=[
	[24,"国际部",-303,-174],[22,"毓秀苑",-225,-151],[54,"含章楼",-156,-171],
	[78,"红旗连锁",-246,-132],[80,"舞东风",-126,-132],[25,"知辛堂",-310,-91],
	[29,"曦园",-217,-98],[73,"体育馆",-73,-107],[61,"田径场",0,0],
	[51,"墨池图书馆",-200,-51],[2,"明德楼",-181,-14],[16,"篮球场",-86,-7],
	[31,"林荫大道",-312,-51],[7,"芙蓉书院",-314,-12],[63,"子云书院",-251,19],
	[62,"墨池书院",-314,48],[19,"博雅楼",-105,61],[5,"南门",-183,91]
]
const PICKS=[103,100,107,8,109,110,106,101,104,111,113,114,2,7,3,31,29,73,75,22,54,78,80,81,51,26,61,17,19,12,1,34,5]
var font:SystemFont
var bold:SystemFont
var root
var search:LineEdit
var tab:=0
var query:=""
var scroll:=0
var zones:Array=[]
var hit_list:Array=[]
var mouse:=Vector2(-1.,-1.)
var message:=""
var timer:=0.
var hint_time:=0.
var tick:=0.
var styles:Dictionary={}
var map_rect:Rect2
var list_rect:Rect2
var menu_rect:Rect2
var map_enabled:=false
var pulse:=0.
var hud_fps:=""

func setup(node:Node3D):
	root=node
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	mouse_filter=Control.MOUSE_FILTER_IGNORE
	font=SystemFont.new()
	font.font_names=PackedStringArray(["Microsoft YaHei UI","Microsoft YaHei","Noto Sans CJK SC","PingFang SC","SimHei"])
	font.font_weight=450
	bold=font.duplicate()
	bold.font_weight=700
	texture_filter=CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	search=LineEdit.new()
	search.placeholder_text="搜索地点或机位编号"
	search.add_theme_font_override("font",font)
	search.add_theme_font_size_override("font_size",19)
	search.add_theme_color_override("font_color",IVORY)
	search.add_theme_color_override("font_placeholder_color",MUTED)
	search.add_theme_color_override("caret_color",MINT)
	var skin=box(Color("203138"),9,EDGE)
	skin.content_margin_left=15.
	skin.content_margin_right=12.
	search.add_theme_stylebox_override("normal",skin)
	search.add_theme_stylebox_override("focus",box(Color("00000000"),9,MINT))
	search.clear_button_enabled=true
	search.text_changed.connect(update_query)
	add_child(search)
	search.hide()
	refresh()

func box(fill:Color,radius:int,border:=Color.TRANSPARENT)->StyleBoxFlat:
	var key=fill.to_html()+str(radius)+border.to_html()
	if key in styles:return styles[key]
	var s=StyleBoxFlat.new()
	s.bg_color=fill
	s.set_corner_radius_all(radius)
	s.anti_aliasing=true
	if border.a>.001:
		s.border_color=border
		s.set_border_width_all(1)
	styles[key]=s
	return s

func rect(x:float,y:float,w:float,h:float,c:Color,r:=10,border:=Color.TRANSPARENT):
	draw_style_box(box(c,r,border),Rect2(x,y,w,h))

func txt(x:float,y:float,s:String,px:int=18,c:Color=Color.WHITE,heavy:=false,w:float=-1.,align:HorizontalAlignment=HORIZONTAL_ALIGNMENT_LEFT):
	draw_string(bold if heavy else font,Vector2(roundf(x),roundf(y)),s,align,w,px,c)

func centered(r:Rect2,s:String,px:int=18,c:Color=Color.WHITE,heavy:=false):
	txt(r.position.x,r.get_center().y+px*.35,s,px,c,heavy,r.size.x,HORIZONTAL_ALIGNMENT_CENTER)

func pill(r:Rect2,title:String,hotkey:String,action:Callable,selected:=false):
	var hover=r.has_point(mouse)
	var bg=(Color("c6f8e1") if hover else MINT) if selected else (Color("32474e") if hover else SHADE)
	var ink=DARK if selected else IVORY
	draw_style_box(box(bg,13,EDGE),r)
	txt(r.position.x+17,r.get_center().y+6,title,18,ink,true)
	var a=Rect2(r.end.x-40,r.get_center().y-12,26,24)
	draw_style_box(box(Color("10313028") if selected else Color("ffffff22"),5),a)
	centered(a,hotkey,14,ink,true)
	zones.append([r,action])

func button(r:Rect2,title:String,action:Callable,on:=false,px:=18):
	var hover=r.has_point(mouse)
	draw_style_box(box((MINT if not hover else Color("d2f7e8")) if on else (Color("354a50") if hover else CARD),9,Color.TRANSPARENT if on else EDGE),r)
	centered(r,title,px,DARK if on else IVORY,on)
	zones.append([r,action])

func keycap(x:float,y:float,key:String,w:float=30.):
	rect(x,y,w,28,Color("ffffff1b"),6,Color("ffffff25"))
	centered(Rect2(x,y,w,28),key,15,IVORY,true)

func notice(s:String):
	message=s
	timer=2.9 if s!="" else 0.
	queue_redraw()

func set_panel(id:int):
	if search.has_focus():search.release_focus()
	search.visible=id==1
	search.text=""
	query=""
	scroll=0
	if id==1:tab=0
	refresh()
	queue_redraw()

func update_query(s:String):
	query=s.strip_edges().to_lower()
	scroll=0
	refresh()
	queue_redraw()

func choose_tab(t:int):
	tab=t
	search.text=""
	search.release_focus()
	update_query("")

func choose_first():
	if hit_list.size()>0:choose(hit_list[0])

func choose(id:int):
	if tab==2:root.go_route(id)
	elif tab==3:root.drop_inside(id)
	else:root.arrive(id)

func refresh():
	hit_list.clear()
	if root==null:return
	var pool:Array=[]
	if tab==3:
		var book:Array=root.lighting.interiors.inventory
		# Allow “芙蓉书院三楼”, “含章207” and “毓秀 2F” with or without spaces.
		var normalized:=query.replace("　"," ").replace("层","楼").replace("号房","").replace("号","")
		for token in ["芙蓉书院","墨池书院","子云书院","含章楼","毓秀苑","芙蓉","墨池","子云","含章","毓秀","寝室","教室","宿舍","北翼","南翼","东翼","西翼","横翼","南排","北排"]:
			if token in ["芙蓉","墨池","子云"] and (token+"书院") in normalized:continue
			if token=="含章" and "含章楼" in normalized:continue
			if token=="毓秀" and "毓秀苑" in normalized:continue
			normalized=normalized.replace(token," "+token+" ")
		for n in range(1,7):
			var floor_label:=str(n)+"楼"
			normalized=normalized.replace("一二三四五六"[n-1]+"楼",floor_label).replace(str(n)+"f",floor_label)
			normalized=normalized.replace(floor_label," "+floor_label+" ")
		var words:=normalized.split(" ",false)
		for id in book.size():
			var entry:Dictionary=book[id]
			var text:String=(entry.label+" "+entry.kind+" "+entry.id+" "+str(int(entry.level))+"楼 "+("宿舍" if entry.kind=="寝室" else "教学楼")).to_lower()
			var matched:=true
			for word in words:
				if word not in text:
					matched=false
					break
			if matched:hit_list.append(id)
		return
	if tab==2:pool=range(14,root.tour.walks.size())+range(14)
	elif tab==0 and query.is_empty():pool=PICKS.duplicate()
	else:pool=range(1,root.tour.spots.size()+1)
	for raw in pool:
		var id:int=raw
		var s:String=root.tour.walks[id].label if tab==2 else root.tour.spots[id-1][0]
		var alias:=""
		if tab!=2:
			if id in [22,23,54,76,77,85,86,87,88,109,110,111,112,113,114,115,116]:alias="宿舍 生活区 寝室"
			if id in [78,79,80,89,94,95,96,99]:alias="超市 小卖部 商店"
			if id in [7,8,9,10,11,62,63,65,81,82,83,84]:alias="教学楼 教室 楼梯"
			if id in [100,101,102,103,104,106,107,108]:alias="连廊 空中走廊 书院 跨院 天桥 露台"
			if id==105:alias="子云书院 教室 教学楼"
			if id in [26,25,97]:alias="食堂 餐厅"
		if query.is_empty() or query in (s+alias).to_lower() or (query.is_valid_int() and id==query.to_int()):hit_list.append(id)

func handle_click(e:InputEventMouseButton)->bool:
	var p=e.position
	if root.panel==1 and search.get_rect().has_point(p):return false
	if root.panel!=0:
		if search.has_focus(): search.release_focus()
		if e.button_index in [MOUSE_BUTTON_WHEEL_UP,MOUSE_BUTTON_WHEEL_DOWN]:
			if root.panel==1:
				scroll=clampi(scroll+(-3 if e.button_index==MOUSE_BUTTON_WHEEL_UP else 3),0,maxi(0,hit_list.size()-7))
				queue_redraw()
			return true
		if e.button_index==MOUSE_BUTTON_RIGHT:
			root.open_panel(0)
			return true
	if e.button_index==MOUSE_BUTTON_LEFT:
		for z in zones:
			if z[0].has_point(p):
				z[1].call()
				queue_redraw()
				return true
		if root.panel==1 and map_rect.has_point(p):
			var uv=(p-map_rect.position)/map_rect.size
			root.go_point(Vector2(-384.,-259.)+uv*Vector2(468.,390.))
			return true
		if root.panel!=0 and not menu_rect.has_point(p):
			root.open_panel(0)
			return true
	return root.panel!=0

func _process(dt:float):
	if root==null:return
	timer-=dt
	hint_time-=dt
	tick-=dt
	pulse+=dt
	var cur:=get_local_mouse_position()
	if root.mouse_grab:cur=Vector2(-1.,-1.)
	if tick<0 or (cur!=mouse and not root.mouse_grab):
		mouse=cur
		tick=.08 if root.panel!=0 else .045
		hud_fps=str(Engine.get_frames_per_second())+" FPS"
		queue_redraw()

func _draw():
	if root==null:return
	zones.clear()
	if root.panel==1:
		draw_directory()
		return
	if root.panel==2:
		draw_help()
		return
	if root.quiet:return
	draw_live()

func draw_live():
	var middle:=size.x*.5
	var base:=size.y
	var moving:bool=root.mouse_grab
	var mode:String="步行" if root.walking else "飞行"
	if root.route.active:mode="接管"
	var scene_name:String=root.tour.spots[root.index-1][0].split(" ",true,1)[1]
	if root.flown:scene_name="校园漫游"
	elif root.room_id>=0:scene_name=root.lighting.interiors.inventory[root.room_id].label
	if root.route.active:scene_name=root.route.title.split(" · ")[0]
	var badge_width:=maxf(267.,123.+bold.get_string_size(scene_name,HORIZONTAL_ALIGNMENT_LEFT,-1,22).x)
	if not moving:
		rect(28,26,badge_width,78,SHADE,16,EDGE)
		draw_texture_rect(ICON,Rect2(42,38,54,54),false)
		txt(112,55,"成都七中   /   高新校区",15,MUTED)
		txt(112,86,scene_name,22,IVORY,true)
		var x=size.x-610.
		pill(Rect2(x-126,26,116,49),"房间","U",root.room_list)
		pill(Rect2(x,26,116,49),mode,"F",root.toggle_walk)
		pill(Rect2(x+126,26,116,49),root.lighting.TIMES[root.lighting.hour],"T",root.set_light.bind((root.lighting.hour+1)%4))
		pill(Rect2(x+252,26,116,49),root.lighting.QUALITY[root.lighting.tier],"G",root.set_quality.bind((root.lighting.tier+1)%3))
		pill(Rect2(x+378,26,140,49),"校园地图","M",root.open_panel.bind(1),true)
		button(Rect2(x+529,26,53,49),"?",root.open_panel.bind(2),false,23)
	else:
		var left=mode+"    /    "+root.lighting.TIMES[root.lighting.hour]+"    ·    "+root.lighting.QUALITY[root.lighting.tier]
		rect(24,24,205,42,SHADE,12,EDGE)
		centered(Rect2(24,24,205,42),left,16,IVORY,true)
		var center:=size*.5
		draw_arc(center,3.3,0.,TAU,19,Color("13212488"),2.6,true)
		draw_circle(center,2.28,Color("ffffffec"),true,-1,true)
	if root.show_fps:
		var y=88. if not moving else 24.
		var stats="%s   ·   %d m"%( [hud_fps,roundi(root.cam.position.y)] )
		rect(size.x-213,y,185,39,SHADE,10,EDGE)
		centered(Rect2(size.x-213,y,185,39),stats,16,MINT,true)
	if root.route.active:draw_replay()
	elif not moving:
		var x=middle-436.
		rect(x,base-103,872,73,SHADE,17,EDGE)
		rect(x+12,base-91,196,49,MINT,11)
		centered(Rect2(x+12,base-91,196,49),"单击画面开始漫游",18,DARK,true)
		zones.append([Rect2(x,base-103,872,73),root.grab_pointer])
		var xx=x+226.
		var keys=[["WASD","移动",66],["Q / E","升降",54],["Shift","加速",58],["滚轮","调速",50],["Esc","释放鼠标",42]]
		if root.walking:keys[1]=["F","飞行",36]
		for entry in keys:
			keycap(xx,base-81,entry[0],entry[2])
			txt(xx+entry[2]+8,base-61,entry[1],16,IVORY)
			xx+=entry[2]+65
		button(Rect2(size.x-163,base-80,134,46),"全屏   F11",root.fullscreen,false,16)
	elif hint_time>0:
		rect(middle-367,base-85,734,52,SHADE,13,EDGE)
		centered(Rect2(middle-367,base-85,734,52),"WASD  移动      鼠标  看向四周      F  切换步行 / 飞行      M  地图      Esc  释放鼠标",17,IVORY)
	if not moving or root.show_fps:
		draw_compass(Vector2(73,base-67))
	if timer>0.:
		var span=clampf(font.get_string_size(message,HORIZONTAL_ALIGNMENT_LEFT,-1,18).x+48.,130.,size.x-90.)
		var y=base-174 if not root.route.active else base-201
		rect(middle-span*.5,y,span,47,DARK,12,EDGE)
		centered(Rect2(middle-span*.5,y,span,47),message,18,MINT,true)

func draw_compass(c:Vector2):
	draw_circle(c,39,SHADE,true,-1,true)
	draw_arc(c,38.5,0,TAU,60,EDGE,1.,true)
	var dir:=Vector2.UP.rotated(root.heading)
	var side:=dir.orthogonal()
	draw_colored_polygon(PackedVector2Array([c+dir*19.,c-side*6.,c+side*6.]),Color("ee936b"))
	draw_colored_polygon(PackedVector2Array([c-dir*16.,c-side*6.,c+side*6.]),IVORY)
	var north=c+dir*27.
	centered(Rect2(north-Vector2(12,12),Vector2(24,24)),"N",13,IVORY,true)

func replay_pause():
	if root.route.distance>=root.route.length:root.route.seek(0.)
	root.route.playing=not root.route.playing

func scrub():
	var x=size.x*.5-254
	root.route.seek((get_local_mouse_position().x-x)/511.)
	root.apply_route()

func draw_replay():
	var r=root.route
	var x=size.x*.5-414.
	var y=size.y-128.
	rect(x,y,828,99,DARK,16,EDGE)
	button(Rect2(x+15,y+19,119,61),("重播" if r.distance>=r.length else ("暂停" if r.playing else "继续"))+"   空格",replay_pause,true)
	txt(x+159,y+37,r.title,19,IVORY,true)
	txt(x+159,y+38,"%.1f×   /   %d m"%( [r.speed,roundi(r.length)] ),16,MUTED,false,512,HORIZONTAL_ALIGNMENT_RIGHT)
	rect(x+160,y+62,511,5,Color("44545b"),3)
	var ratio:float=r.distance/maxf(.01,r.length)
	rect(x+160,y+62,maxf(2,511*ratio),5,MINT,3)
	draw_circle(Vector2(x+160+511*ratio,y+64),7,MINT,true,-1,true)
	zones.append([Rect2(x+157,y+47,518,36),scrub])
	button(Rect2(x+693,y+19,119,61),"自由移动",root.stop_route)

func scroll_page(d:int):
	scroll=clampi(scroll+d,0,maxi(0,hit_list.size()-7))
	queue_redraw()

func draw_directory():
	draw_rect(Rect2(Vector2.ZERO,size),Color("0613199e"))
	var x=roundf(size.x*.5-728.)
	var y=roundf(size.y*.5-425.)
	menu_rect=Rect2(x,y,1456,850)
	draw_style_box(box(Color("122128fb"),23,EDGE),menu_rect)
	draw_texture_rect(ICON,Rect2(x+29,y+22,45,45),false)
	txt(x+90,y+56,"校园地图",26,IVORY,true)
	txt(x+227,y+54,"成都七中  ·  高新校区",18,MUTED)
	txt(x+651,y+54,"点击地名直达",16,MUTED)
	txt(x+785,y+54,"北 ↑",17,IVORY,true)
	map_rect=Rect2(x+30,y+88,816,680)
	draw_texture_rect(MAP,map_rect,false,Color(.84,.88,.89))
	var hovered=-1
	for pin in PINS:
		var p=world_px(Vector2(pin[2],pin[3]))
		var text:String=pin[1]
		var w:=22.+bold.get_string_size(text,HORIZONTAL_ALIGNMENT_LEFT,-1,16).x
		var bounds=Rect2(p.x-w*.5,p.y-16,w,32)
		var over=bounds.has_point(mouse)
		if over:hovered=pin[0]
		var is_shop=pin[0] in [78,80]
		var chosen=pin[0]==root.index and not root.flown
		var bg:Color=(MINT if over else (COPPER if is_shop else Color("10272be9")))
		draw_style_box(box(bg,8,(IVORY if chosen else Color("ffffffe0"))),bounds)
		centered(bounds,text,16,DARK if over else IVORY,true)
		zones.append([bounds,root.move_to.bind(pin[0])])
	var eye=world_px(Vector2(root.cam.position.x,root.cam.position.z))
	if map_rect.has_point(eye):
		var dir=Vector2.UP.rotated(-root.heading)
		draw_circle(eye,14.+2.*sin(4.*pulse),Color("ffab5045"),true,-1,true)
		draw_colored_polygon(PackedVector2Array([eye+dir*23.,eye+dir.orthogonal()*6.,eye-dir.orthogonal()*6.]),Color("fbaf4c"))
		draw_circle(eye,9,Color("5c3a18"),true,-1,true)
		draw_circle(eye,7,IVORY,true,-1,true)
		draw_circle(eye,5,Color("fb9128"),true,-1,true)
	draw_circle(Vector2(x+41,y+804),6,Color("fb9128"))
	txt(x+58,y+810,"当前位置",17,IVORY,true)
	txt(x+173,y+810,"点地图空白处飞至上空",17,MUTED)
	button(Rect2(x+524,y+783,142,42),"全校鸟瞰",root.move_to.bind(1),false,17)
	button(Rect2(x+678,y+783,168,42),"回到明德楼",root.move_to.bind(2),false,17)
	var xx=x+875.
	var w=551.
	button(Rect2(xx,y+23,80,45),"精选",choose_tab.bind(0),tab==0)
	button(Rect2(xx+89,y+23,121,45),"机位  %d"%root.tour.spots.size(),choose_tab.bind(1),tab==1)
	button(Rect2(xx+219,y+23,116,45),"导览  %d"%root.tour.walks.size(),choose_tab.bind(2),tab==2)
	button(Rect2(xx+344,y+23,124,45),"房间  %d"%root.lighting.interiors.room_count,choose_tab.bind(3),tab==3)
	button(Rect2(xx+483,y+23,68,45),"关闭",root.open_panel.bind(0),false,16)
	search.position=Vector2(xx,y+87)
	search.size=Vector2(w,49)
	search.placeholder_text="楼名、楼层或模型房号   如   芙蓉 3楼   /   含章 207" if tab==3 else ("搜索导览路线" if tab==2 else "搜索地点或机位编号")
	list_rect=Rect2(xx,y+152,w,613)
	if hit_list.is_empty():
		txt(xx+18,y+207,"没有找到相关地点",22,IVORY,true)
		txt(xx+18,y+246,"试试“芙蓉 3楼”、“寝室”或单个房号。" if tab==3 else "试试“体育馆”、“宿舍”或机位编号。",18,MUTED)
	for slot in 7:
		var pos=scroll+slot
		if pos>=hit_list.size():break
		var id:int=hit_list[pos]
		var spot:int=id if tab!=2 else int(root.tour.walks[id].frames[0])
		var entry:Dictionary={}
		if tab==3:
			entry=root.lighting.interiors.inventory[id]
			spot=[8,8,105,110,109][int(entry.block)-1]
		var row=Rect2(xx,y+152+slot*88,w-11,80)
		var hover=row.has_point(mouse)
		var active:bool=(root.route.active and root.route.number==id) if tab==2 else root.index==id and not root.flown
		if tab==3:active=root.room_id==id
		draw_style_box(box(Color("34494e") if hover else (Color("263b41") if active else Color("1b2d34")),10,MINT if active else Color.TRANSPARENT),row)
		var src=Rect2(((spot-1)%9)*200,floori((spot-1)/9.)*108,200,108)
		if tab==3:
			src=Rect2((id%25)*150,floori(id/25.)*81,150,81)
			draw_texture_rect_region(UNITS,Rect2(xx+8,row.position.y+7,123,66),src)
		else:draw_texture_rect_region(PREV,Rect2(xx+8,row.position.y+7,123,66),src)
		var name:String=root.tour.spots[spot-1][0].split(" ",true,1)[1] if tab!=2 else root.tour.walks[id].label
		var hint:String=("机位  %02d"%spot) if tab!=2 else ("导览  %02d    /    点击自动行走"%(id+1))
		if tab==3:
			name=entry.label
			hint="%s   /   %d 楼    ·    模型房号"%[entry.kind,int(entry.level)]
		txt(xx+151,row.position.y+31,hint,15,MINT if active or hover else MUTED)
		txt(xx+150,row.position.y+60,name,18,IVORY,true,340)
		txt(xx+w-56,row.position.y+48,"→",22,MINT if hover else MUTED)
		zones.append([row,choose.bind(id)])
	var fraction:=minf(1.,7./maxf(1.,hit_list.size()))
	var pos_y:float=602.*scroll/maxf(7.,hit_list.size())
	rect(xx+w-4,y+155,4,602,Color("263940"),2)
	rect(xx+w-4,y+155+pos_y,4,602*fraction,MINT,2)
	txt(xx,y+810,"%d – %d    /    %d"%( [mini(scroll+1,hit_list.size()),mini(scroll+7,hit_list.size()),hit_list.size()] ),17,MUTED)
	button(Rect2(xx+301,y+783,119,42),"上一页",scroll_page.bind(-7),false,16)
	button(Rect2(xx+432,y+783,119,42),"下一页",scroll_page.bind(7),false,16)

func world_px(p:Vector2)->Vector2:
	return map_rect.position+(p-Vector2(-384,-259))/Vector2(468,390)*map_rect.size

func set_sensitivity(s:float):
	root.sensitivity=s
	root.store_setting("sensitivity",s)

func set_fov(s:float):
	root.free_fov=s
	root.store_setting("fov",s)

func draw_help():
	draw_rect(Rect2(Vector2.ZERO,size),Color("06131990"))
	var x=roundf(size.x*.5-540.)
	var y=roundf(size.y*.5-365.)
	menu_rect=Rect2(x,y,1080,730)
	draw_style_box(box(Color("122128fc"),23,EDGE),menu_rect)
	draw_texture_rect(ICON,Rect2(x+35,y+28,50,50),false)
	txt(x+103,y+61,"漫游设置",28,IVORY,true)
	txt(x+259,y+58,"成都七中  ·  高新校区",18,MUTED)
	button(Rect2(x+904,y+28,139,49),"返回    Esc",root.open_panel.bind(0),false,17)
	var a=x+43.
	var b=x+550.
	txt(a,y+135,"画面",20,MINT,true)
	txt(b,y+135,"键盘与鼠标",20,MINT,true)
	var rows=[["画质",root.lighting.QUALITY,root.lighting.tier,root.set_quality],
		["时段",root.lighting.TIMES,root.lighting.hour,root.set_light],
		["视野",["窄","标准","广"],[48.,58.,73.].find(root.free_fov),set_fov],
		["灵敏度",["慢","标准","快"],[.0013,.00225,.00345].find(root.sensitivity),set_sensitivity]]
	for i in rows.size():
		var row=rows[i]
		var yy=y+162+i*69.
		txt(a,yy+29,row[0],17,IVORY)
		var w=350./row[1].size()
		for j in row[1].size():
			var val:Variant=j
			if i==2:val=[48.,58.,73.][j]
			elif i==3:val=[.0013,.00225,.00345][j]
			button(Rect2(a+89+j*w,yy,w-8,45),row[1][j],row[3].bind(val),j==row[2],17)
	var desc=["降低渲染分辨率，保留太阳阴影。","原生分辨率，实时阴影与环境遮蔽。","更远的精细树冠，间接光与屏幕空间反射。"]
	txt(a,y+460,desc[root.lighting.tier],16,MUTED)
	var shortcuts=[["L   J   N   U","露台、教室、寝室、房间列表"],["单击 / Esc","锁定或释放鼠标"],["WASD  /  方向键","移动  /  转头"],["Q  E   /   F","下降、上升  /  飞行与步行"],["Shift   Ctrl   滚轮","加速、慢行、调速"],["M   /   空格","地图与导览  /  暂停或继续"],["G   T   H","画质、光照、隐藏界面"],["Z   /   F2   F3","按住放大  /  拍照、帧率"],["B   /   V","收藏当前视角  /  返回收藏"],["R   /   Home","明德楼  /  恢复当前机位"],["0 – 9   /   PgUp  PgDn","常用地点  /  前后房间或机位"],["F1   /   F11","帮助  /  切换全屏"]]
	for i in shortcuts.size():
		var yy=y+176.+i*36.
		txt(b,yy,shortcuts[i][0],16,BEIGE,true)
		txt(b+211,yy,shortcuts[i][1],17,IVORY)
	button(Rect2(a,y+503,209,53),"打开校园地图",root.open_panel.bind(1),true)
	button(Rect2(a+222,y+503,209,53),"切换全屏",root.fullscreen)
	draw_line(Vector2(a,y+614),Vector2(x+1038,y+614),EDGE,1.)
	txt(a,y+652,"漫游照片保存在系统图片文件夹下的「七高漫游」。",16,MUTED)
	txt(a,y+684,"连廊层位、房号和室内布置依据影像推定。",16,MUTED)
	button(Rect2(x+851,y+638,184,54),"退出漫游",root.get_tree().quit,false,17)
