extends Node3D

## 仅在显式加入本场景时启用。移动校园时可把本场景与校园放在同一个父节点下。
var _last_height:float=-200.
@export var adapt_to_height:=true

func _process(_dt:float):
	if not adapt_to_height:return
	var cam:=get_viewport().get_camera_3d()
	if cam==null:return
	var h:=maxf(0.,to_local(cam.global_position).y)
	if absf(h-_last_height)<1.:return
	_last_height=h
	var mix_value:=smoothstep(24.,145.,h)
	$Sun.directional_shadow_max_distance=maxf(144.,h*2.32+50.)
	$Sun.directional_shadow_split_3=lerpf(.49,.826,mix_value)
	$Sun.directional_shadow_split_2=lerpf(.227,.629,mix_value)
	$Sun.directional_shadow_split_1=lerpf(.076,.377,mix_value)
	$World.environment.fog_density=.00042/(1.+maxf(0.,h-18.)*.014)
