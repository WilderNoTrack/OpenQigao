extends SceneTree
var w=preload("res://scripts/ground.gd").new()
var fails:=0
var total:=0

func _init():
	run.call_deferred()

func v(a:Array)->Vector3:
	return Vector3(a[0],a[1],a[2])
func run():
	var holder:=Node3D.new()
	root.add_child(holder)
	w.request(holder)
	for tick in 1200:
		await physics_frame
		w.poll()
		if w.ok:break
	if not w.ok:
		print("LOAD FAILURE")
		quit(2)
		return
	var tour:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://data/tour.json"))
	for r in tour.walks:
		check_route(r,false)
		check_route(r,true)
	print("Guide core ",total," segments, ",fails," errors")
	if not "--guides" in OS.get_cmdline_user_args():
		var rooms:Array=JSON.parse_string(FileAccess.get_file_as_string("res://data/rooms.json"))
		var ok:=0
		for data in rooms:
			var before:=fails
			var leg:={"label":data.id,"points":data.walk}
			check_route(leg,false,true)
			check_route(leg,true,true)
			if data.kind=="教室":
				var end:Array=data.walk[-1]
				var p:=v(data.center)
				var door:=v(data.door)
				var forward:Vector3=Vector3.FORWARD.rotated(Vector3.UP,deg_to_rad(float(data.yaw)))
				var crossing:Vector3=door+forward*5.8*float(data.scale[1])
				var right:=Vector3.RIGHT.rotated(Vector3.UP,deg_to_rad(float(data.yaw)))
				var a:Vector3=crossing+right*1.104
				var c:Vector3=crossing-right*.65
				# A second, independent test enters the front door beside the teacher's platform.
				var front:={"label":str(data.id)+" 前门","points":[[a.x,a.y,a.z],[crossing.x,crossing.y,crossing.z],[c.x,c.y,c.z]]}
				check_route(front,false,true)
				check_route(front,true,true)
			if before==fails:ok+=1
		print("Rooms ",ok," of ",rooms.size()," successful with both approaches")
	print("Checks complete ",total," segments, ",fails," errors")
	quit(1 if fails>0 else 0)

func check_route(r:Dictionary,reverse:bool,compact:=false):
	var list:Array=r.points.duplicate()
	if reverse:list.reverse()
	var start:Vector3=v(list[0])
	var failures:=0
	var space:=.0
	if not w.land(start+Vector3.UP*1.59):
		print("invalid start ",start)
		w.feet=start
		failures+=1
	for i in range(1,list.size()):
		var p:Vector3=v(list[i])
		var step:Vector3=p-w.feet
		step.y=0.
		space+=step.length()
		w.advance(step)
		total+=1
		var diff:Vector3=p-w.feet
		if Vector2(diff.x,diff.z).length()>.012 or absf(diff.y)>.208:
			if failures<3:print("skip ",i," ",w.feet," -> ",p," gap ",diff)
			failures+=1
			w.feet=p
	if not compact or failures:print("test ", r.label," ",("down" if reverse else "up")," ",list.size()," ",roundf(space*10.)/10.," m bad ",failures)
	fails+=failures
