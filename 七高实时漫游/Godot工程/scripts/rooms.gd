extends RefCounted
## Shared interiors are always resident, so approaching a classroom causes no disk I/O.
## Only write a compact MultiMesh prefix when a camera actually crosses a cell threshold.
const CELL:=16.
const RADIUS:=[27.,16.,13.5]
var batches:Array=[]
var last:=Vector3.INF
var last_tier:=-1
var count:=0
var total:=0
var all_rooms:=false
var fills:Array[OmniLight3D]=[]
var inventory:Array=[]
var room_cells:Dictionary={}
var room_count:=0

func address(p:Vector3)->Vector2i:
	return Vector2i(floori(p.x/CELL),floori(p.z/CELL))

func setup(root:Node3D):
	all_rooms=root.args.has("--all-rooms")
	for b in root.get_tree().get_nodes_in_group("room_sets"):
		if not root.is_ancestor_of(b):continue
		var data:MultiMesh=b.multimesh
		var copy:=MultiMesh.new()
		copy.transform_format=MultiMesh.TRANSFORM_3D
		copy.mesh=data.mesh
		copy.instance_count=data.instance_count
		var cells:Dictionary={}
		for i in data.instance_count:
			var t:=data.get_instance_transform(i)
			var key:=address(t.origin)
			if not cells.has(key):cells[key]=[]
			cells[key].append(t)
		total+=data.instance_count
		if not all_rooms:
			copy.visible_instance_count=0
			b.multimesh=copy
			batches.append([b,copy,cells,int(b.get_meta("detail_layer")),[],data])
	if all_rooms:count=total
	inventory=JSON.parse_string(FileAccess.get_file_as_string("res://data/rooms.json"))
	room_count=inventory.size()
	if not root.args.has("--no-occluders"):
		preload("res://scripts/occluders.gd").new().setup(root,inventory)
	for row in inventory:
		var number:String=str(int(row.level)*100+int(str(row.id).get_slice("·",2)))
		row["code"]=number
		row["label"]=str(row.id).get_slice("·",0).replace("｜"," ")+ "  "+number
		var p:Vector3=root.v(row.center)
		var key:=address(p)
		if not room_cells.has(key):room_cells[key]=[]
		room_cells[key].append([p,row.kind=="教室",deg_to_rad(float(row.yaw))])
	# Match the figure on the wall. Page Up/Down now follows one storey in order.
	inventory.sort_custom(func(a,b):
		if int(a.block)!=int(b.block):return int(a.block)<int(b.block)
		return int(a.code)<int(b.code))
	for i in 16:
		var light:=OmniLight3D.new()
		light.name="室内柔光"
		light.shadow_enabled=false
		light.light_specular=.033
		light.light_bake_mode=Light3D.BAKE_DISABLED
		light.light_color=Color("fff7ed")
		light.omni_attenuation=1.08
		light.visible=false
		root.get_node("Lights").add_child(light,true)
		fills.append(light)
	print("Interior cells ",room_cells.size()," rooms ",room_count," placements ",total," uncapped ",all_rooms)

func set_test_all(enable:bool):
	# Only the renderer benchmark calls this. Toggle whole-site rendering without reloading.
	for row in batches:
		var instance:MultiMeshInstance3D=row[0]
		row[4]=[null]
		instance.custom_aabb=AABB()
		instance.multimesh=row[5] if enable else row[1]
		instance.visible=enable
	all_rooms=enable
	count=total if enable else 0
	last_tier=-1

func sync(eye:Vector3,tier:int,day:int,force:=false):
	if not force and last_tier==tier and last.distance_squared_to(eye)<.23:return
	last=eye
	last_tier=tier
	var center:=address(eye)
	var close:Array=[]
	if eye.y<49.:
		for i in range(-2,3):
			for j in range(-2,3):
				var c:=center+Vector2i(i,j)
				if room_cells.has(c):close.append(c)
	if not all_rooms:
		count=0
		for row in batches:
			var view:MultiMeshInstance3D=row[0]
			var data:MultiMesh=row[1]
			var buckets:Dictionary=row[2]
			var limit:float=RADIUS[row[3]]*[.925,1.,1.18][tier]
			var active:Array=[]
			for cell in close:
				if not buckets.has(cell):continue
				for tr in buckets[cell]:
					var dp:Vector3=tr.origin+Vector3.UP*1.6-eye
					dp.y*=2.82 if row[3]==0 else 2.44
					if dp.length_squared()<=limit*limit:active.append(tr)
			count+=active.size()
			if row[4]==active:continue
			row[4]=active
			view.visible=not active.is_empty()
			var bb:=AABB()
			for n in active.size():
				data.set_instance_transform(n,active[n])
				var item:AABB=active[n]*data.mesh.get_aabb()
				bb=item if n==0 else bb.merge(item)
			data.visible_instance_count=active.size()
			view.custom_aabb=bb
	# Fill only nearby rooms. Limited ranges keep illumination within the room footprint.
	var candidates:Array=[]
	for cell in close:
		for info in room_cells[cell]:
			var p:Vector3=info[0]
			var diff:=eye-p-Vector3.UP*1.58
			diff.y*=3.8
			var d:=diff.length()
			if d>10.8:continue
			candidates.append([d,info])
	candidates.sort_custom(func(a,b):return a[0]<b[0])
	var used:=0
	for pair in candidates:
		if used>=fills.size():break
		var info:Array=pair[1]
		var p:Vector3=info[0]
		var study:bool=info[1]
		var delta:=Vector3.FORWARD.rotated(Vector3.UP,info[2])*(1.993 if study else 1.422)
		for side in [-1,1]:
			var lamp:=fills[used]
			lamp.position=p+delta*float(side)+Vector3.UP*(3.081 if study else 2.696)
			lamp.omni_range=5.238 if study else 3.46
			lamp.light_energy=(1.32 if study else .872)*(1.-smoothstep(7.9,10.8,pair[0]))*[1.,1.18,1.36,.94][day]
			lamp.visible=true
			used+=1
	for i in range(used,fills.size()):fills[i].visible=false
