extends Node3D
## 可复用校园底图。不会捕获输入、改变分辨率、替换相机或调整项目的渲染设置。
@export_group("Campus")
@export var use_collision:=true
@export_flags_3d_physics var walk_layer:int=1
@export var indoor_lights:=true
@export var use_overview:=true
@export_range(20,165,1) var detailed_foliage_metres:float=88.
var _high:=false
var _pose:Transform3D
var _elapsed:=0.
var _materials:Array[ShaderMaterial]=[]
var _data:Dictionary

func _ready():
	if use_collision:
		var pack:PackedScene=preload("res://QigaoCampus/data/walk.scn")
		var bodies:=pack.instantiate()
		for body in bodies.get_children():
			if body is StaticBody3D:body.collision_layer=walk_layer
		add_child(bodies)
	for target in get_tree().get_nodes_in_group("near_trees"):
		if is_ancestor_of(target):target.visibility_range_end=detailed_foliage_metres
	for target in get_tree().get_nodes_in_group("far_trees"):
		if is_ancestor_of(target):target.visibility_range_begin=detailed_foliage_metres
	for title in ["campus","glass","water"]:
		_materials.append(load("res://QigaoCampus/data/"+title+".tres"))
	_data=preload("res://QigaoCampus/data/locations.gd").SITE
	if indoor_lights:_place_lights()
	_rebase()

func _rebase():
	_pose=global_transform
	for mat in _materials:
		mat.set_shader_parameter("world_to_campus",_pose.affine_inverse())

func _process(delta:float):
	_elapsed+=delta
	if _elapsed<.15:return
	_elapsed=0.
	if not global_transform.is_equal_approx(_pose):_rebase()
	var viewer:=get_viewport().get_camera_3d()
	if viewer==null:return
	var altitude:=to_local(viewer.global_position).y
	var distant:bool=altitude>(108. if _high else 119.) and use_overview
	if _high!=distant:
		_high=distant
		$Grounds.visible=not distant
		$Overview.visible=distant

func _xyz(p:Array)->Vector3:
	return Vector3(p[0],p[1],p[2])

## 1 到 99 号实景机位。仅返回世界变换，由宿主自行决定何时使用。
func camera_pose(number:int)->Transform3D:
	var item:Array=_data.spots[clampi(number,1,_data.spots.size())-1]
	var direction:=_xyz(item[2]).normalized()
	var angle:=atan(float(item[4])*36./float(item[3]))
	var axes:=Basis.looking_at(direction,Vector3.UP).rotated(direction.cross(Vector3.UP).normalized(),angle)
	return global_transform*Transform3D(axes,_xyz(item[1]))

## 1 到 14 号路线的世界坐标，不加眼高。
func route_points(number:int)->PackedVector3Array:
	var points:=PackedVector3Array()
	for p in _data.walks[clampi(number,1,_data.walks.size())-1].points:
		points.append(to_global(_xyz(p)))
	return points

func _place_lights():
	var bulbs:=Node3D.new()
	bulbs.name="LocalLights"
	add_child(bulbs)
	for row in _data.lamps:
		var tag:String=row[4]
		var extent:float=row[2]
		if "散射" in tag or "反射" in tag or "补光" in tag or extent>10.:continue
		var light:=OmniLight3D.new()
		light.position=_xyz(row[0])+_xyz(row[5])*.36
		var c:Array=row[3]
		light.light_color=Color(c[0],c[1],c[2])
		light.light_energy=clampf(float(row[1])*.0075,.27,5.8)*1.25
		light.omni_range=clampf(extent*1.4+1.45,3.25,12.)
		light.omni_attenuation=.82
		light.light_specular=.015
		light.light_bake_mode=Light3D.BAKE_DISABLED
		light.distance_fade_enabled=true
		light.distance_fade_begin=30.
		light.distance_fade_length=13.
		bulbs.add_child(light)
