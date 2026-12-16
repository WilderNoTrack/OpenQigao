extends RefCounted

## Arc-length playback. The view follows a soft tangent while the footpath stays on its treads.
var path:=PackedVector3Array()
var lengths:=PackedFloat64Array()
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
	path.clear()
	lengths.clear()
	length=0.
	# These are measured polylines. Interpolate by distance without generating Frenet frames
	# for collinear segments or changing the position of the stair landings.
	for p in route.points:
		var point:=Vector3(p[0],p[1],p[2])
		if not path.is_empty():
			var step:=point.distance_to(path[-1])
			if step<.0001:continue
			length+=step
		path.append(point)
		lengths.append(length)
	distance=0.
	bias=Vector2.ZERO
	speed=1.
	rotation=aim(0.)
	active=true
	playing=true

func at(s:float)->Vector3:
	if s<=0.:return path[0]
	if s>=length:return path[-1]
	var i:=clampi(lengths.bsearch(s),1,path.size()-1)
	return path[i-1].lerp(path[i],(s-lengths[i-1])/(lengths[i]-lengths[i-1]))

func aim(s:float)->Vector2:
	var d:=at(s+1.55)-at(s-.29)
	if d.length_squared()<.000001:
		d=at(s)-at(s-1.28)
	var forward:=d.normalized()
	return Vector2(atan2(-forward.x,-forward.z),clampf(asin(clampf(forward.y,-1.,1.))*.53-.057,-.45,.4))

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
