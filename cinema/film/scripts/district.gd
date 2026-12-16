extends Node3D
# Plates behind the school. Loaded only by the new aerial shot.
var mat=StandardMaterial3D.new()
func col(s:String)->Color:return Color(s).srgb_to_linear()
func commit(geo:Mesh,entries:Array,tones:bool,shade:=true):
	if entries.size()==0:return
	var m=MultiMesh.new()
	m.transform_format=MultiMesh.TRANSFORM_3D
	m.mesh=geo
	m.use_colors=tones
	m.instance_count=entries.size()
	for i in entries.size():
		var a=entries[i]
		var b:Basis
		if tones:
			b=Basis(Vector3.UP,a[6])*Basis.from_scale(Vector3(a[3],a[4],a[5]))
			m.set_instance_color(i,col(a[7]))
		else:
			b=Basis(Vector3.UP,a[5])*Basis.from_scale(Vector3(a[3],a[4],a[3]))
		m.set_instance_transform(i,Transform3D(b,Vector3(a[0],a[1],a[2])))
	var mm=MultiMeshInstance3D.new()
	mm.multimesh=m
	if not shade:mm.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(mm)
func planting(list:Array,source:Array):
	var pool=[]
	for n in source:
		if not str(n.name).begins_with("香樟") and not str(n.name).begins_with("乔木"):continue
		var mesh:Mesh=n.mesh if n is MeshInstance3D else n.multimesh.mesh
		if not pool.has(mesh):pool.append(mesh)
		if pool.size()>=9:break
	if pool.is_empty():
		print("no crowns in ",source[0].name)
		return
	print("Orchard ",pool.size()," / ",list.size())
	for i in pool.size():
		var group=[]
		for j in range(i,list.size(),pool.size()):group.append(list[j])
		commit(pool[i],group,false)
func build(light):
	mat.vertex_color_use_as_albedo=true
	mat.cull_mode=BaseMaterial3D.CULL_DISABLED
	mat.roughness=.83
	var data=JSON.parse_string(FileAccess.get_file_as_string("res://data/district.json"))
	var unit=BoxMesh.new()
	unit.material=mat
	commit(unit,data[0],true)
	var st=SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for tri in data[1]:
		var a=Vector3(tri[0][0],tri[0][1],tri[0][2])
		var b=Vector3(tri[1][0],tri[1][1],tri[1][2])
		var c=Vector3(tri[2][0],tri[2][1],tri[2][2])
		var n=(b-a).cross(c-a).normalized()
		if n.y<0.:n=-n
		for p in [a,c,b]:
			st.set_normal(n)
			st.set_color(col(tri[3]))
			st.add_vertex(p)
	var roof=MeshInstance3D.new()
	roof.mesh=st.commit()
	roof.material_override=mat
	add_child(roof)
	var leaf=[[],[]]
	for t in data[2]:leaf[int(t[6])].append(t)
	planting(leaf[0],light.far_list)
	planting(leaf[1],light.near_list)
