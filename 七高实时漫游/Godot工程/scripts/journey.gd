extends RefCounted

## Arc-length playback. The view follows a soft tangent while the footpath stays on its treads.
var path:Curve3D
var length:=0.
var distance:=0.
var playing:=false
var active:=false
var number:=0
var speed:=1.
var title:=""
var rotation:=Vector2.ZERO
var bias:=Vector2.ZERO

func start(id:int,route:Dictionary):
	number=id
	title=route.label
	path=Curve3D.new()
	path.bake_interval=.052
	for p in route.points:
		path.add_point(Vector3(p[0],p[1],p[2]))
	length=path.get_baked_length()
	distance=0.
	bias=Vector2.ZERO
	speed=1.
	rotation=aim(0.)
	active=true
	playing=true

func at(s:float)->Vector3:
	return path.sample_baked(clampf(s,0.,length))

func aim(s:float)->Vector2:
	var d:=at(s+1.55)-at(s-.29)
	if d.length_squared()<.000001:
		d=at(s)-at(s-1.28)
	var forward:=d.normalized()
	return Vector2(atan2(-forward.x,-forward.z),clampf(asin(forward.y)*.53-.057,-.45,.4))

func seek(progress:float):
	distance=clampf(progress,0.,1.)*length
	rotation=aim(distance)
	bias=Vector2.ZERO

func advance(delta:float):
	if playing:
		distance=minf(length,distance+delta*1.86*speed)
		if distance>=length:playing=false
	var target:=aim(distance)
	var blend:=1.-exp(-delta*8.2)
	rotation.x=lerp_angle(rotation.x,target.x,blend)
	rotation.y=lerpf(rotation.y,target.y,blend)

func view_pos()->Vector3:
	var p:Vector3=at(distance)
	# 5-tap height filtering suppresses tread shake on stairs without cutting through rails.
	p.y=(at(distance-.27).y+2.*at(distance-.135).y+3.*p.y+2.*at(distance+.135).y+at(distance+.27).y)/9.+1.59
	return p

func look()->Vector2:
	return rotation+bias
