extends RefCounted
## Only walls and slabs confirmed by the module are used: no pane, open door or courtyard
## is covered. One small batch per spatial cell, built once when opening a campus.
var vertices:=PackedVector3Array()
var indices:=PackedInt32Array()
func quad(a:Vector3,b:Vector3,c:Vector3,d:Vector3):
	var i:=vertices.size()
	vertices.push_back(a)
	vertices.push_back(b)
	vertices.push_back(c)
	vertices.push_back(d)
	for n in [0,1,2,0,2,3]:indices.push_back(i+n)

func block(t:Transform3D,study:bool):
	var r:=3.73 if study else 1.818
	var f:=4.284 if study else 3.121
	var h:=3.75 if study else 3.236
	var base:=-.023
	for y in [base,h]:
		quad(t*Vector3(-r,y,-f),t*Vector3(r,y,-f),t*Vector3(r,y,f),t*Vector3(-r,y,f))
	for signum in [-1.,1.]:
		if study:
			var z:float=4.397*signum
			quad(t*Vector3(-r,.036,z),t*Vector3(r,.036,z),t*Vector3(r,3.723,z),t*Vector3(-r,3.723,z))
		else:
			var x:float=1.88*signum
			quad(t*Vector3(x,.026,-f),t*Vector3(x,3.178,-f),t*Vector3(x,3.178,f),t*Vector3(x,.026,f))
	if study:
		quad(t*Vector3(3.894,.021,-2.292),t*Vector3(3.894,2.677,-2.292),t*Vector3(3.894,2.677,2.292),t*Vector3(3.894,.021,2.292))
	else:
		for sx in [-1.,1.]:
			quad(t*Vector3(.629*sx,.033,3.31),t*Vector3(1.871*sx,.033,3.31),t*Vector3(1.871*sx,3.194,3.31),t*Vector3(.629*sx,3.194,3.31))
func setup(root:Node3D,book:Array):
	var cells:Dictionary={}
	for row in book:
		var p:Vector3=root.v(row.center)
		var key:=Vector2i(floori(p.x/21.),floori(p.z/21.))
		if not cells.has(key):cells[key]=[]
		cells[key].append(row)
	for cell in cells:
		vertices.clear()
		indices.clear()
		for room in cells[cell]:
			var pos:Vector3=root.v(room.center)
			var scales:Vector3=Vector3(room.scale[0],room.scale[2],room.scale[1])
			var t:=Transform3D(Basis(Vector3.UP,deg_to_rad(float(room.yaw))).scaled_local(scales),pos)
			block(t,room.kind=="教室")
		var cover:=ArrayOccluder3D.new()
		cover.set_arrays(vertices,indices)
		var node:=OccluderInstance3D.new()
		node.occluder=cover
		root.get_node("Grounds").add_child(node)
	root.get_viewport().use_occlusion_culling=true
	print("Occlusion cells ",cells.size())
