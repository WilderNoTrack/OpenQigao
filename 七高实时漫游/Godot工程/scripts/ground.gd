extends RefCounted

## Feet are simulated separately from the view. A lateral margin and three height
## tests keep the eye away from walls. Only horizontal input is used in walk mode.
const EYES:=1.59
const UP_STEP:=.298
const DROP:=.58
const RADIUS:=.145
const FILE:="res://data/walk.scn"
var host:Node3D
var bodies:Node3D
var feet:=Vector3.ZERO
var q:=PhysicsRayQueryParameters3D.new()
var space:PhysicsDirectSpaceState3D
var ok:=false
var requested:=false
var frames:=0

func request(node:Node3D):
	host=node
	q.hit_back_faces=true
	q.hit_from_inside=false
	q.collide_with_areas=false
	if host.get_tree().has_meta("ground_cache"):
		requested=true
		activate(host.get_tree().get_meta("ground_cache"))
		host.get_tree().remove_meta("ground_cache")
	else:
		requested=(ResourceLoader.load_threaded_request(FILE,"PackedScene")==OK)

func activate(area:PackedScene):
	bodies=area.instantiate()
	host.add_child(bodies)
	space=host.get_world_3d().direct_space_state
	print("Walk surfaces ",bodies.get_child_count()," in ",Time.get_ticks_msec()," ms")
	frames=2

func poll():
	if ok or not requested:return
	if bodies==null:
		if ResourceLoader.load_threaded_get_status(FILE)!=ResourceLoader.THREAD_LOAD_LOADED:return
		var area:PackedScene=ResourceLoader.load_threaded_get(FILE)
		activate(area)
	else:
		frames-=1
		if frames<=0:ok=true

func ray(a:Vector3,b:Vector3)->Dictionary:
	q.from=a
	q.to=b
	return space.intersect_ray(q)

func floor_below(p:Vector3,to_y:float)->Vector3:
	var hit:=ray(p,Vector3(p.x,to_y,p.z))
	if hit.is_empty() or absf(hit.normal.y)<.60:return Vector3.INF
	return hit.position

func land(eye:Vector3)->bool:
	if not ok:return false
	var point:=floor_below(eye+Vector3.UP*.065,-2.8)
	if not point.is_finite() or point.y<-.83:return false
	if not ray(point+Vector3.UP*.16,point+Vector3.UP*(EYES+.073)).is_empty():return false
	feet=point
	return true

func free_path(p:Vector3,step:Vector3)->bool:
	if step.length_squared()<.000000001:return true
	var ahead:=step.normalized()
	var right:=Vector3(-ahead.z,0.,ahead.x)
	var probe:=p+Vector3.UP*1.04
	var reach:=step+ahead*RADIUS
	if not ray(probe,probe+reach).is_empty():return false
	if not ray(probe,probe+reach+right*RADIUS).is_empty():return false
	if not ray(probe,probe+reach-right*RADIUS).is_empty():return false
	var toe:=p+Vector3.UP*(UP_STEP+.02)
	if not ray(toe,toe+step+ahead*.067).is_empty():return false
	var brow:=p+Vector3.UP*EYES
	return ray(brow,brow+reach).is_empty()

func attempt(step:Vector3)->bool:
	if step.length_squared()<.000000001:return false
	if not free_path(feet,step):return false
	var dest:=feet+step
	var contact:=floor_below(dest+Vector3.UP*UP_STEP,dest.y-DROP)
	if not contact.is_finite() or contact.y<-.83:return false
	if not ray(contact+Vector3.UP*.265,contact+Vector3.UP*(EYES+.064)).is_empty():return false
	feet=contact
	return true

func advance(delta:Vector3)->bool:
	var pieces:=maxi(1,ceili(delta.length()/.062))
	var move:=Vector3(delta.x,0.,delta.z)/pieces
	var changed:=false
	for i in pieces:
		if attempt(move) or attempt(Vector3(move.x,0,0)) or attempt(Vector3(0,0,move.z)):
			changed=true
	return changed
