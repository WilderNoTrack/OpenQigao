extends SceneTree
## Native Godot 4.7 resource compiler. Run in a rendering context for 3D texture data.
var src: FileAccess
var meshes := {}
var mat: Array[ShaderMaterial] = []
var campus := Node3D.new()
var lookup := {}
var base_dir: String
var grid_tex: ImageTexture3D
var noise_tex: ImageTexture
var room_tex: ImageTexture3D

func _init() -> void:
	compile.call_deferred()

func compile() -> void:
	var args := OS.get_cmdline_user_args()
	if args.is_empty():
		printerr("Pass the directory with campus.dat and bake.dat.")
		quit(2)
		return
	base_dir = args[0]
	print("Compile resources ", base_dir)
	var aerial:bool="aerial" in args
	if not aerial:bake_textures()
	if "texture" in args:
		quit()
		return
	for title in ["campus","glass","water"]:
		if aerial:
			mat.append(load("res://data/"+title+".tres"))
			continue
		var m := ShaderMaterial.new()
		m.shader = load("res://shaders/"+title+".gdshader")
		m.resource_name = title
		m.set_shader_parameter("sky_grid",grid_tex)
		m.set_shader_parameter("detail_map",noise_tex)
		if title=="campus":m.set_shader_parameter("room_volume",room_tex)
		save(m,"res://data/"+title+".tres")
		mat.append(m)
	src = FileAccess.open(base_dir.path_join("aerial.dat" if aerial else "campus.dat"),FileAccess.READ)
	var keys: Array = meta()
	for j in keys.size():
		var model := ArrayMesh.new()
		model.resource_name = keys[j]
		for s in src.get_32():
			var id := src.get_32()
			var n := src.get_32()
			var nind := src.get_32()
			var ar := []
			ar.resize(Mesh.ARRAY_MAX)
			ar[Mesh.ARRAY_VERTEX] = src.get_buffer(n*12).to_vector3_array()
			ar[Mesh.ARRAY_NORMAL] = src.get_buffer(n*12).to_vector3_array()
			var bytes := src.get_buffer(n*4)
			var colors := PackedColorArray()
			colors.resize(n)
			for i in n:
				var z := i*4
				colors[i] = Color8(bytes[z],bytes[z+1],bytes[z+2],bytes[z+3])
			ar[Mesh.ARRAY_COLOR] = colors
			ar[Mesh.ARRAY_TEX_UV] = src.get_buffer(n*8).to_vector2_array()
			ar[Mesh.ARRAY_INDEX] = src.get_buffer(nind*4).to_int32_array()
			model.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,ar)
			model.surface_set_material(s,mat[id])
		meshes[keys[j]] = model
		if j%60==0:print("Array mesh ",j," ",Time.get_ticks_msec())
	campus.name = "校园建筑与景观"
	var count := 0
	for group in meta():
		var layer_name: String = group[0]
		if layer_name not in lookup:
			var folder := Node3D.new()
			folder.name = layer_name
			campus.add_child(folder)
			folder.owner = campus
			lookup[layer_name] = folder
		var folder: Node3D = lookup[layer_name]
		var a := batch(folder,group[1],group[3])
		if layer_name.begins_with("25 "):
			assert(a is MultiMeshInstance3D)
			a.add_to_group("room_sets",true)
			a.set_meta("detail_layer",0 if group[1].begins_with("室内陈设") else (1 if group[1].begins_with("室内近景") else 2))
			if a.get_meta("detail_layer")!=0:a.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if group[2] != "":
			var b := batch(folder,group[2],group[3])
			# LOD matching uses the same AABB for both representations.
			var bounds := a.get_aabb().merge(b.get_aabb())
			a.custom_aabb = bounds
			b.custom_aabb = bounds
			a.visibility_range_end = 53
			b.visibility_range_begin = 53
			a.visibility_range_end_margin = 2.4
			b.visibility_range_begin_margin = 2.4
			a.add_to_group("near_trees",true)
			b.add_to_group("far_trees",true)
			count+=1
		elif group[1].begins_with("商品柜"):
			a.visibility_range_end=42
			a.visibility_range_end_margin=3.0
	print("batches ", count, " ",Time.get_ticks_msec())
	if aerial:
		archive(campus,"res://data/aerial.scn")
		campus.free()
		src.close()
		quit()
		return
	archive(campus,"res://data/grounds.scn")
	campus.free()
	var physics := Node3D.new()
	physics.name="行走碰撞"
	var tris := 0
	for layer in meta():
		var n := src.get_32()
		tris+=n
		var obj := StaticBody3D.new()
		obj.name = layer
		physics.add_child(obj)
		obj.owner=physics
		var shape := ConcavePolygonShape3D.new()
		shape.backface_collision=true
		shape.set_faces(src.get_buffer(n*36).to_vector3_array())
		var part := CollisionShape3D.new()
		part.shape=shape
		part.name="地面与墙"
		obj.add_child(part)
		part.owner=physics
	print("triangles ",tris," bytes left ",src.get_length()-src.get_position())
	archive(physics,"res://data/walk.scn")
	physics.free()
	src.close()
	print("Done ",Time.get_ticks_msec())
	quit()

func meta() -> Array:
	var n := src.get_32()
	var data: Array = JSON.parse_string(src.get_buffer(n).get_string_from_utf8())
	return data

func transform_of(v: Array) -> Transform3D:
	var b:=Basis(Vector3.UP,v[3]).scaled_local(Vector3(v[4],v[5],v[6]))
	return Transform3D(b,Vector3(v[0],v[1],v[2]))

func batch(parent: Node3D, key: String, placements: Array) -> GeometryInstance3D:
	var thing: GeometryInstance3D
	if placements.size()==1:
		var ob := MeshInstance3D.new()
		ob.mesh=meshes[key]
		ob.transform=transform_of(placements[0])
		thing=ob
	else:
		var mm := MultiMesh.new()
		mm.transform_format=MultiMesh.TRANSFORM_3D
		mm.mesh=meshes[key]
		mm.instance_count=placements.size()
		for i in placements.size():
			mm.set_instance_transform(i,transform_of(placements[i]))
		var batch_node:=MultiMeshInstance3D.new()
		batch_node.multimesh=mm
		thing=batch_node
	thing.name = key.validate_node_name()
	thing.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_DOUBLE_SIDED
	parent.add_child(thing,true)
	thing.owner=campus
	return thing

func save(thing: Resource, path: String, compressed:=false)->void:
	var flags:=ResourceSaver.FLAG_CHANGE_PATH
	if compressed:flags |= ResourceSaver.FLAG_COMPRESS
	var result := ResourceSaver.save(thing,path,flags)
	if result==OK:thing.take_over_path(path)
	print("write ",path," ",error_string(result)," ",Time.get_ticks_msec())
	if result!=OK:
		quit(1)

func archive(node: Node, path: String) -> void:
	var scene := PackedScene.new()
	if scene.pack(node)!=OK:quit(2)
	save(scene,path,true)

func bake_textures() -> void:
	var f := FileAccess.open(base_dir.path_join("bake.dat"),FileAccess.READ)
	var w := f.get_32()
	var d := f.get_32()
	var h := f.get_32()
	var slices:Array[Image]=[]
	for z in h:
		slices.append(Image.create_from_data(w,d,false,Image.FORMAT_RG8,f.get_buffer(w*d*2)))
	grid_tex=ImageTexture3D.new()
	var result:=grid_tex.create(Image.FORMAT_RG8,w,d,h,false,slices)
	print("volume ",w," ",d," ",h," ",error_string(result))
	save(grid_tex,"res://data/sky_grid.res",true)
	var img:=Image.create_from_data(1024,1024,false,Image.FORMAT_RGBA8,f.get_buffer(1024*1024*4))
	img.generate_mipmaps()
	noise_tex=ImageTexture.create_from_image(img)
	save(noise_tex,"res://data/detail.res",true)
	f.close()
	f=FileAccess.open(base_dir.path_join("room_light.dat"),FileAccess.READ)
	w=f.get_32()
	d=f.get_32()
	h=f.get_32()
	slices.clear()
	for z in h:
		slices.append(Image.create_from_data(w,d,false,Image.FORMAT_RG8,f.get_buffer(w*d*2)))
	room_tex=ImageTexture3D.new()
	result=room_tex.create(Image.FORMAT_RG8,w,d,h,false,slices)
	print("indoor light ",w," x ",d," x ",h," ",error_string(result))
	save(room_tex,"res://data/room_light.res",true)
	f.close()
