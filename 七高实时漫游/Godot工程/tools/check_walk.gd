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
	print("Checks complete ",total," segments, ",fails," errors")
	quit(1 if fails>0 else 0)

func check_route(r:Dictionary,reverse:bool):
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
	print("test ", r.label," ",("down" if reverse else "up")," ",list.size()," ",roundf(space*10.)/10.," m bad ",failures)
	fails+=failures
