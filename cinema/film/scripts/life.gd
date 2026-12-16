extends Node3D
# Original foreground props built in metres for the campus film.
var props:Node3D
var materials:Dictionary={}
var font:=SystemFont.new()
var rng:=RandomNumberGenerator.new()
var ball:MeshInstance3D
var ink:MeshInstance3D
var specks:Array=[]
var leaves:Array=[]
var flight:Array=[]
var second:=0.
var paper_basis:=Basis(Vector3.BACK,Vector3.RIGHT,Vector3.UP)
var face_basis:=Basis(Vector3.BACK,Vector3.UP,Vector3.LEFT)
func _ready():
	font.font_names=PackedStringArray(["STXingkai","华文行楷","KaiTi","楷体","Microsoft YaHei"])
	font.antialiasing=TextServer.FONT_ANTIALIASING_GRAY
	font.generate_mipmaps=true

func mat(hex:String,r=.7,m=0.)->StandardMaterial3D:
	var key=hex+str(r)+str(m)
	if materials.has(key):return materials[key]
	var x:=StandardMaterial3D.new()
	x.albedo_color=Color(hex)
	x.roughness=r
	x.metallic=m
	x.cull_mode=BaseMaterial3D.CULL_DISABLED
	materials[key]=x
	return x
func node(p:Node3D,v:Vector3)->Node3D:
	var n:=Node3D.new()
	p.add_child(n)
	n.position=v
	return n
func shape(p:Node3D,mesh:Mesh,paint:Material,v:Vector3)->MeshInstance3D:
	var n:=MeshInstance3D.new()
	p.add_child(n)
	n.mesh=mesh
	n.material_override=paint
	n.position=v
	n.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	return n
func box(p:Node3D,v:Vector3,s:Vector3,c:String,r=.74)->MeshInstance3D:
	var mesh:=BoxMesh.new()
	mesh.size=s
	return shape(p,mesh,mat(c,r),v)
func cone(p:Node3D,v:Vector3,w:Vector3,ra:float,rb:float,paint:Material,steps:=18)->MeshInstance3D:
	var mesh:=CylinderMesh.new()
	mesh.height=v.distance_to(w)
	mesh.radial_segments=steps
	mesh.rings=1
	mesh.top_radius=rb
	mesh.bottom_radius=ra
	var n:=shape(p,mesh,paint,(v+w)*.5)
	n.basis=Basis(Quaternion(Vector3.UP,(w-v).normalized()))
	return n
func facet(p:Node3D,verts:Array,surf:String)->MeshInstance3D:
	var st:=SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for v in verts:st.add_vertex(v)
	st.generate_normals()
	return shape(p,st.commit(),mat(surf),Vector3.ZERO)
func label(p:Node3D,v:Vector3,b:Basis,value:String,px:float,color:String)->Label3D:
	var l=Label3D.new()
	p.add_child(l)
	l.font=font
	l.font_size=128
	l.outline_size=0
	l.pixel_size=px/128.
	l.texture_filter=BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC
	l.shaded=true
	l.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	l.modulate=Color(color)
	l.text=value
	l.position=v
	l.basis=b
	return l
func warm(p:Vector3,energy:float,r:float,hex:String,shadows:bool,size:=.05):
	var lamp:=OmniLight3D.new()
	props.add_child(lamp)
	lamp.position=p
	lamp.light_color=Color(hex)
	lamp.light_energy=energy
	lamp.omni_range=r
	lamp.light_specular=.28
	lamp.light_size=size
	lamp.shadow_enabled=shadows
	lamp.shadow_bias=.025
	lamp.shadow_normal_bias=.23
	lamp.shadow_blur=1.85
	return lamp

func pen(p:Node3D):
	var a:=Vector3.FORWARD
	cone(p,a*-.085,a*-.080,.00018,.0012,mat("3d3936"),12)
	cone(p,a*-.080,a*-.065,.0012,.0041,mat("edbe85"),12)
	cone(p,a*-.065,a*.062,.0041,.0041,mat("e9a32e",.4),6)
	cone(p,a*.062,a*.064,.00415,.00415,mat("274437",.46),6)
	cone(p,a*.064,a*.074,.00422,.00422,mat("d2b782",.32,.79),22)
	for i in 3:
		cone(p,a*(.065+i*.002),a*(.0656+i*.002),.00434,.00434,mat("8a7557",.24,.74))
	cone(p,a*.074,a*.083,.00395,.00395,mat("d58067"))
func leaf(p:Node3D,hex:String):
	# A folded fan of ginkgo with an open notch and radial veins.
	var end=Vector3(.029,.001,0.)
	var start=Vector3(-.037,.00045,-.0044)
	cone(p,start,Vector3.ZERO,.00049,.00027,mat("ac803a"),6)
	var verts:Array=[]
	for i in 32:
		var ang:float=(i-16)*.069
		var r:float=.043+sin(i*2.3)*.0015-.006*exp(-absf(ang)*12.)
		var rim=Vector3(cos(ang)*r,.0017+cos(ang*5.)*.0012+sin(i*3.)*.00045,sin(ang)*r)
		if i>0:verts.append_array([Vector3.ZERO,end,rim])
		if i%4==1:cone(p,Vector3(0,.00013,0),rim*.91+Vector3.UP*.00013,.00014,.000065,mat("d1a740"),4)
		end=rim
	facet(p,verts,hex)
func paper_plane(p:Node3D):
	var tip:=Vector3(.087,.052,0)
	for s in [-1.,1.]:
		var back:=Vector3(-.078,.0012,0)
		var fold:=Vector3(-.078,.031,s*.011)
		var flap:=Vector3(-.069,.023,s*.062)
		var rim:=Vector3(.020,.043,s*.029)
		facet(p,[tip,back,fold],"e5dccb" if s<0 else "fff8e7")
		facet(p,[tip,fold,flap,tip,flap,rim],"fff9ee" if s>0 else "f2ead9")
		facet(p,[flap,rim,Vector3(-.062,.023,s*.047)],"ddd1ba")
func notebook(p:Node3D):
	box(p,Vector3(0,.001,0),Vector3(.217,.002,.318),"26473f")
	for s in [-1.,1.]:
		var leaf_root=node(p,Vector3(0,0,s*.078))
		box(leaf_root,Vector3(0,.0046,0),Vector3(.209,.0055,.154),"e2d5b3")
		for i in 4:
			box(leaf_root,Vector3(0,.0037+i*.00124,s*i*.00008),Vector3(.2101-i*.0002,.00042,.1545-i*.00023),"fbf6e1")
		box(leaf_root,Vector3(0,.00834,0),Vector3(.210,.00056,.1539),"fffbe8")
		for i in 20:
			var x:float=.070-.00835*i
			box(leaf_root,Vector3(x,.00873,0),Vector3(.00033,.00008,.133),"bc7767" if i==0 else "9ab8c0")
		box(leaf_root,Vector3(.075,.00873,-.046),Vector3(.00042,.00008,.041),"b5574d")
		box(leaf_root,Vector3(-.006,.008725,-.052),Vector3(.172,.00008,.00033),"d8968e")
	box(p,Vector3(0,.00745,0),Vector3(.21,.00094,.00212),"9e855f")
	box(p,Vector3(-.011,.0091,.0022),Vector3(.237,.0006,.003),"992e20")
	label(p,Vector3(.043,.0091,-.077),paper_basis,"盛安街六六六号",.0175,"223e57")
	label(p,Vector3(.084,.0091,-.046),paper_basis,"六月　 晴",.0088,"3b5a72")
	label(p,Vector3(.085,.0091,.119),paper_basis,"成都七中",.0089,"8a392e")
	var plant=node(p,Vector3(-.015,.0094,.053))
	plant.rotation.y=-.85
	leaf(plant,"eba72a")
	var pencil=node(p,Vector3(-.039,.0132,.081))
	pencil.rotation.y=.82
	pen(pencil)

func classroom():
	var centre:=Vector3(-313.83,1.14657,-29.706)
	var pad=node(props,centre+Vector3(.006,0.,.026))
	pad.rotation.y=.079
	notebook(pad)
	var plane=node(props,centre+Vector3(.1,0,.244))
	plane.rotation.y=-.78
	paper_plane(plane)
	var covers=["20566e","8aaab6","45352b","d8ceb2","b15441","efe0bf","586e4b","ddaf67"]
	var rows=[-29.706,-28.989,-28.038,-27.330,-26.170,-25.462,-24.511,-23.794]
	for j in 6:
		for k in 8:
			if (j==5 and k==0) or rng.randf()>.72:continue
			var desk=node(props,Vector3(-309.39-.888*j,centre.y,rows[k]))
			var penholder=node(desk,Vector3(.138,0.,.216*rng.randf_range(-1.,1.)))
			penholder.rotation.y=rng.randf_range(-.3,.23)
			var y:=0.
			for h in rng.randi_range(1,4):
				var book=node(penholder,Vector3(0,y,0.))
				book.rotation.y=rng.randf_range(-.146,.143)
				var thick=rng.randf_range(.012,.035)
				var paint=covers[rng.randi_range(0,7)]
				box(book,Vector3(0,thick*.5,0),Vector3(.216,thick,.153),"efe7d5")
				for top in [0.,thick]:
					box(book,Vector3(0,top,0),Vector3(.22,.0015,.156),paint)
				box(book,Vector3(0,thick*.5,-.078),Vector3(.22,thick,.003),paint)
				box(book,Vector3(.042,thick+.001,0),Vector3(.018,.0009,.121),"faf2e1")
				y+=thick+.0019
			if rng.randf()<.45:
				var z:=.255 if penholder.position.z<0. else -.247
				var lid:Color=Color("386457") if k%2==0 else Color("486d82")
				cone(desk,Vector3(.102,0,z),Vector3(.102,.178,z),.034,.033,mat(lid.to_html(false),.38,.21),28)
				cone(desk,Vector3(.102,.171,z),Vector3(.102,.195,z),.0335,.032,mat("c0b9a4",.25,.71),28)
				cone(desk,Vector3(.102,.195,z),Vector3(.102,.217,z),.032,.032,mat("d9d7cb",.3),28)
			elif k%3!=0:
				var open=node(desk,Vector3(-.089,0,.008))
				open.rotation.y=rng.randf_range(-.21,.16)
				box(open,Vector3(0,.0035,0),Vector3(.208,.007,.31),"f6f0dc")
				box(open,Vector3(0,.0075,0),Vector3(.208,.0004,.0026),"aa9676")
				for l in 10:
					box(open,Vector3(.074-.016*l,.0074,-.08),Vector3(.0015,.0003,.117),"86949d")
	# A little chalk on either side of the unlit screen.
	label(props,Vector3(-307.367,2.677,-28.87),face_basis,"三角函数",.151,"d4dfd6")
	label(props,Vector3(-307.367,2.298,-28.87),face_basis,"y = sin x",.146,"d4dfd6")
	label(props,Vector3(-307.367,2.651,-24.68),face_basis,"六月     星期五",.134,"dfdbc2")
	var p:=Vector3(-307.367,2.192,-24.64)
	for off in [Vector3.UP*.32,Vector3.BACK*.533]:cone(props,p-off,p+off,.004,.004,mat("dfdbbf"),6)
	for i in 35:
		var q:float=i/35.*2.-1.
		var z:=q+2./35.
		cone(props,p+Vector3(0,sin(PI*q)*.16,q*.48),p+Vector3(0,sin(PI*z)*.16,z*.48),.0057,.0057,mat("ebe3bd"),6)
	warm(centre+Vector3(.24,.557,-.286),.52,1.69,"ffda94",true,.026)
	warm(Vector3(-310.63,2.9,-29.71),1.64,6.9,"ffe0a7",false)
	suspended(centre+Vector3(1.45,.99,.82),Vector3(2.03,.995,1.46),123,.0015)

func suspended(pos:Vector3,spread:Vector3,count:int,r:float):
	var mesh:=SphereMesh.new()
	mesh.radial_segments=5
	mesh.rings=2
	mesh.radius=r
	mesh.height=r*2
	var glow=mat("ffdb98").duplicate()
	glow.emission_enabled=true
	glow.emission=Color("ffdb9e")
	glow.emission_energy_multiplier=1.14
	for i in count:
		var rest=pos+Vector3(rng.randf_range(-1.,1.),rng.randf_range(-1.,1.),rng.randf_range(-1.,1.))*spread
		var n=shape(props,mesh,glow,rest)
		n.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		specks.append([n,rest,rng.randf()*30.,rng.randf_range(.31,1.19)])

func gym():
	var mesh:=SphereMesh.new()
	mesh.radius=.122
	mesh.height=.244
	mesh.radial_segments=128
	mesh.rings=72
	var leather:=ShaderMaterial.new()
	leather.shader=preload("res://shaders/leather.gdshader")
	ball=shape(props,mesh,leather,Vector3.ZERO)
	var s:=PlaneMesh.new()
	s.size=Vector2(.68,.68)
	var shadow:=ShaderMaterial.new()
	shadow.shader=preload("res://shaders/penumbra.gdshader")
	ink=shape(props,s,shadow,Vector3.ZERO)
	ink.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	warm(Vector3(-72.61,3.72,-104.4),5.1,7.82,"ffdea0",true,.58)
	warm(Vector3(-74.27,2.67,-109.44),1.48,6.32,"fff6db",false)
func bounce(t:float):
	var hit:float=.449
	var v:float=3.665
	var h:float=.5*9.81*(hit*hit-t*t)
	if t>hit:
		var dt=t-hit
		while dt>2.*v/9.81 and v>.128:
			dt-=2.*v/9.81
			v*=.776
		h=maxf(0.,v*dt-4.905*dt*dt) if v>.128 else 0.
	var u:float=1.-exp(-.433*t)
	var loc:=Vector3(-73.705+2.82*u,.7605,-106.003-1.41*u)
	ball.position=loc+Vector3.UP*(.122+h)
	ball.basis=Basis(Vector3(-.44,0.,-.89).normalized(),u*7.56+1.05*t+.68)*Basis(Vector3.BACK,.78)
	ink.position=loc+Vector3(0,.005,0)
	ink.scale=Vector3.ONE*(.72+1.98*h)
	ink.material_override.set_shader_parameter("amount",.89/(1.+8.3*h))
func prepare(shot:Dictionary):
	if is_instance_valid(props):props.free()
	props=node(self,Vector3.ZERO)
	specks=[]
	leaves=[]
	flight=[]
	carp=[]
	wingpair=[]
	plants=[]
	glints=[]
	rng.seed=7908+int(shot.index)
	match shot.name:
		"pond":
			dragonfly()
			smallgarden()
		"waters":smallgarden()
		"arrival":
			swifts(5)
			wildflowers()
		"courtyard":koi(.134)
		"track":swifts(4)
		"trees":avenue()
		"lesson":classroom()
		"bounce","hall":gym()
func pose(shot:Dictionary,t:float):
	second=t
	if plants.size():rippling(t)
	if is_instance_valid(skimmer):skim(t)
	if flight.size():flock(shot,t)
	if carp.size():swim(t)
	if leaves.size():gust(t)
	if is_instance_valid(ball):bounce(t-51.)
	for a in specks:
		var u:float=t*.75+a[2]
		a[0].position=a[1]+Vector3(.086*cos(u),.08*sin(u*.57),.12*cos(u*.84))
		a[0].scale=Vector3.ONE*(.59+.4*sin(u*1.64))*a[3]

# Small-scale motion is evaluated at shutter time, independent of workstation speed.
func wildflowers():
	var st=SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var petal=["f7a487","f02e2e","cc182b","e65350","f0432d","cc2246","eb534b","f2a078"]
	var greenery=["55752d","537136","5b6923","43602c"]
	for i in 3210:
		var side:=rng.randf()*TAU
		var q:=sqrt(rng.randf()) if i<1900 else rng.randf_range(.928,1.022)
		var rad:=rng.randf_range(.032,.068)
		var depth:=sin(side)*q
		var x:=cos(side)*q
		var y:=.354+.121*sqrt(maxf(0.,1.-q*q))+rng.randf_range(-.061,.041)
		if i>=1900:y=rng.randf_range(.203,.351)
		var head:=Vector3(1.695*x,y,.783*depth)
		var tilt:Vector3=Vector3(x*.8+rng.randf_range(-.31,.3),(.596 if i<1900 else .112)+rng.randf_range(-.2,.35),depth*.59+.12).normalized()
		var co=petal[rng.randi_range(0,petal.size()-1)]
		if i<798 or (i>=1900 and (i%3==0 or y<.239)):
			co=greenery[i%4]
			rad*=1.54
			head.y-=.052
		var a:=tilt.cross(Vector3.RIGHT).normalized()
		var b:=a.cross(tilt).normalized()
		for j in (3 if i<345 else 5):
			var u0:float=TAU*j/(3 if i<345 else 5)+side
			var u:Vector3=(cos(u0)*a+sin(u0)*b)*rad
			var v:Vector3=(cos(u0)*b-sin(u0)*a)*rad*.38
			var rim:Vector3=head+u*.82+tilt*rad*.31
			var col:=Color(co).srgb_to_linear()
			triangle(st,head,rim+v,rim-v,col)
			triangle(st,rim-v,rim+v,head+u+tilt*rad*.2,col.lightened(.044))
		if i>=345:triangle(st,head+a*rad*.22+tilt*.008,head-b*rad*.22+tilt*.008,head+(b-a)*rad*.22+tilt*.008,Color("efb349").srgb_to_linear())
	st.generate_normals()
	var paint:=mat("ffffff").duplicate()
	paint.vertex_color_use_as_albedo=true
	shape(props,st.commit(),paint,Vector3(-182.6,0,96.365))
	oval(props,Vector3(-182.6,.237,96.365),Vector3(1.703,.154,.746),"425328")
func triangle(st:SurfaceTool,a:Vector3,b:Vector3,c:Vector3,col:Color):
	st.set_color(col)
	st.add_vertex(a)
	st.add_vertex(b)
	st.add_vertex(c)
func swifts(n:int):
	for i in n:
		var bird=node(props,Vector3.ZERO)
		var wings:Array=[]
		cone(bird,Vector3(-.109,0.,0.),Vector3(.075,0.,0.),.011,.036,mat("403d3e"),8)
		cone(bird,Vector3(.073,0.,0.),Vector3(.107,.003,0.),.035,.005,mat("3b393a"),8)
		for side in [-1.,1.]:
			var root=node(bird,Vector3.ZERO)
			var elbow:=Vector3(.049,.026,.114*side)
			var a:=Vector3(.056,0,0)
			var b:=Vector3(-.033,.012,.102*side)
			var c:=Vector3(-.065,0,0)
			facet(root,[a,elbow,b,a,b,c],"302d32")
			var hand=node(root,elbow)
			facet(hand,[Vector3.ZERO,Vector3(-.12,-.045,.14*side),b-elbow],"302d32")
			facet(bird,[c,Vector3(-.189,-.013,.052*side),Vector3(-.111,.001,0.)],"423b39")
			wings.append([root,hand,side])
		bird.scale*=rng.randf_range(.87,1.026)
		flight.append([bird,wings,rng.randf_range(0.,TAU),rng.randf_range(4.11,5.74),i])
func flock(shot:Dictionary,t:float):
	for entry in flight:
		var bird:Node3D=entry[0]
		var phase:float=entry[2]
		var index:float=entry[4]
		var path:Vector3
		var u:float
		if shot.name=="arrival":
			u=t-10.53-.195*index
			path=Vector3(-182.6+u*9.7,22.32+sin(u*1.1+phase)*.667+index*.247,36.9-u*7.93-index*2.33)
			bird.rotation.y=.678
		else:
			u=t-43.83-.227*index
			path=Vector3(39.4+u*9.33,9.45+sin(u*.65+phase)*.96+index*.53,-16.54-u*6.4-index*2.02)
			bird.rotation.y=.52
		bird.position=path
		bird.rotation.x=.18*sin(u*.95+phase)
		bird.rotation.z=.064*cos(u*1.2+phase)
		var f:float=t*entry[3]*TAU+phase
		var power:float=smoothstep(-.41,.31,sin(u*3.67+phase))
		for wing in entry[1]:
			wing[0].rotation.x=-wing[2]*(.05+.13*cos(u*3.12)+.651*power*sin(f))
			wing[1].rotation.x=-wing[2]*(.058+.465*power*sin(f-.86))
func avenue():
	suspended(Vector3(-321.,3.16,-51.48),Vector3(19.42,3.06,3.84),263,.0081)
	for j in 63:
		var pos:=Vector3(-340.78+rng.randf()*34.65,rng.randf_range(2.1,8.48),-51.7+rng.randf_range(-3.76,3.57))
		var n=node(props,pos)
		leaf(n,["e4a338","f8c452","b9a741","ba8845","e0ac4d","ada03a"][j%6])
		n.scale=Vector3.ONE*rng.randf_range(.69,1.63)
		leaves.append([n,pos,rng.randf()*TAU,rng.randf_range(.52,1.19)])
func gust(t:float):
	for entry in leaves:
		var n:Node3D=entry[0]
		var dt:=t-64.5
		var u:float=dt*entry[3]
		var phase:float=entry[2]
		var c:Vector3=entry[1]+Vector3(.62*sin(2.*u+phase)+.436*u,-u*.77+.176*cos(u*3.+phase),.346*sin(3.3*u+phase)+.206*u)
		var q:=smoothstep(.133,.36,c.y)
		n.position=Vector3(c.x,maxf(.122,c.y),c.z)
		n.rotation=Vector3(q*(u*2.63+phase),phase+.85*u,q*(.956*sin(u*4.67+phase)))


var carp:Array=[]
func oval(parent:Node3D,cent:Vector3,axes:Vector3,hex:String)->Node3D:
	var mesh:=SphereMesh.new()
	mesh.radius=.5
	mesh.height=1.
	mesh.radial_segments=21
	mesh.rings=12
	var n:=shape(parent,mesh,mat(hex,.33),cent)
	n.scale=axes*2.
	return n
func koi(h:float):
	var places=[[-204.721,-41.711,-.42],[-204.96,-40.919,.19],[-205.31,-41.215,-.121],[-207.61,-40.2,2.04],[-205.27,-39.6,2.95],[-206.78,-45.71,3.12],[-203.79,-44.89,1.11],[-203.04,-45.68,-.26],[-209.71,-46.71,1.41],[-207.71,-45.12,-.35]]
	for j in places.size():
		var a:Node3D=node(props,Vector3.ZERO)
		var base:String=["dd4220","f5cf9a","d64218","b33824","dda650","ff9848","f7dabb"][j%7]
		oval(a,Vector3.ZERO,Vector3(.167,.039,.052),base)
		oval(a,Vector3(.091,.002,0.),Vector3(.078,.034,.043),"e15524" if j%3==1 else "f0ad64" if j%3==0 else "e46726")
		if j%4!=2:oval(a,Vector3(.008,.027,.013),Vector3(.047,.016,.029),"f7d6a0" if j%3!=1 else "d54916")
		var tail:=node(a,Vector3(-.103,0.,0.))
		cone(tail,Vector3.ZERO,Vector3(-.081,0,0),.032,.011,mat(base),10)
		for side in [-1.,1.]:
			facet(tail,[Vector3(-.071,0.,0.),Vector3(-.155,.005,side*.06),Vector3(-.121,.003,0.)],base)
			facet(a,[Vector3(.079,0.,.027*side),Vector3(.005,0.,side*.091),Vector3(-.011,.003,side*.038)],base)
			oval(a,Vector3(.121,.019,side*.031),Vector3(.007,.006,.006),"392424")
		a.scale=Vector3.ONE*rng.randf_range(.85,1.165)
		carp.append([a,tail,Vector3(places[j][0],h-.004,places[j][1]),places[j][2],rng.randf_range(0.,TAU),rng.randf_range(.257,.39)])
func swim(t:float):
	for fish in carp:
		var u:float=t-37.5
		var a:float=fish[3]+.145*sin(2.13*u+fish[4])
		var forward:=Vector3(cos(fish[3]),0,-sin(fish[3]))
		fish[0].position=fish[2]+u*fish[5]*forward+Vector3.UP*(.0034*sin(u*3.+fish[4]))
		fish[0].rotation.y=a+.072*sin(u*12.+fish[4])
		fish[1].rotation.y=.43*sin(u*12.+fish[4]-.83)
var skimmer:Node3D
var wingpair:Array=[]
func dragonfly():
	skimmer=node(props,Vector3.ZERO)
	var head=Vector3(.027,.0015,0)
	oval(skimmer,head,Vector3(.006,.005,.005),"6c2810")
	oval(skimmer,Vector3(.014,0.,0.),Vector3(.013,.0056,.0056),"a03515")
	cone(skimmer,Vector3(.01,.001,0.),Vector3(-.046,.006,0.),.0038,.00135,mat("c53d13"),9)
	for side in [-1.,1.]:
		oval(skimmer,head+Vector3(.001,.0,side*.004),Vector3(.004,.004,.003),"40301d")
		for j in 2:
			var wing=node(skimmer,Vector3(.014-j*.009,.003,0.))
			var f:float=.019-.035*j
			var n:=facet(wing,[Vector3.ZERO,Vector3(f+.004,.004,.057*side),Vector3(f-.011,.003,.041*side),Vector3.ZERO,Vector3(f-.011,.003,.041*side),Vector3(-.010,.001,.022*side)],"ffe6bd")
			n.material_override=mat("ffd9a6").duplicate()
			n.material_override.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA
			n.material_override.albedo_color=Color("fff0bf99")
			n.material_override.emission_enabled=true
			n.material_override.emission=Color("663b1a")
			cone(wing,Vector3.ZERO,Vector3(f+.004,.004,.055*side),.00035,.00019,mat("764c25"),6)
			wingpair.append([wing,side,j])
func skim(t:float):
	skimmer.position=Vector3(-215.32-2.02*t,.448+.091*sin(t*5.13)+.132*t,-99.862-.44*t+.37*sin(t*2.4))
	skimmer.rotation.y=PI-.18+.41*cos(t*2.4)
	for w in wingpair:w[0].rotation.x=w[1]*(.184+.46*sin(t*TAU*24.3+w[2]*1.02))
# Water garden. Restore the original pad and willow positions from the modelling file, then give
# them separate botanical geometry at the near-focus camera scale.
var plants:Array=[]
var glints:Array=[]
func batch(st:SurfaceTool,f:float):
	st.generate_normals()
	var m=ShaderMaterial.new()
	m.shader=preload("res://shaders/orchard.gdshader")
	m.set_shader_parameter("variety",f)
	plants.append(m)
	return shape(props,st.commit(),m,Vector3.ZERO)
func strand(st:SurfaceTool,l:Vector3,r:Vector3,c:Vector3,h:Vector3,base:Color,tip:Color)->void:
	st.set_color(base)
	st.add_vertex(l)
	st.add_vertex(r)
	st.set_color(tip)
	st.add_vertex(c)
	st.add_vertex(c)
	st.set_color(base)
	st.add_vertex(r)
	st.set_color(tip)
	st.add_vertex(h)
func padpoint(o:Vector3,v:float,theta:float,r:float)->Vector3:
	var edge:=1.+.015*cos(theta*19.)+.026*sin(theta*4.)+.033*sin(theta*8.)
	var y:=r*(.046*v*v+.04*v*v*v*cos(theta*4.)+.0057*v*sin(theta*21.))
	return o+Vector3(r*v*edge*cos(theta),y,r*v*.906*edge*sin(theta))
func broad(st:SurfaceTool,o:Vector3,r:float):
	var phi=rng.randf()*TAU
	var c0=Color(["476e42","54763b","486f37","355b3f","5a863a","486c3b","567745"][rng.randi()%7]).srgb_to_linear()
	var c1=c0.lightened(.032)
	for i in 64:
		var a:float=phi+i*(TAU-.218)/64.
		var b:=a+(TAU-.218)/64.
		for j in 4:
			var tip:=float(j+1)*.25
			var q=padpoint(o,tip,a,r)
			var p=padpoint(o,tip,b,r)
			var color:Color=c0.lerp(c1,tip)
			if j==0:triangle(st,o,q,p,c0.lightened(.024))
			else:strand(st,padpoint(o,tip-.25,a,r),padpoint(o,tip-.25,b,r),q,p,c0,color)
			if i%4==0:
				var d:=Vector3(-sin(a),0.,cos(a))*(.00036+.00064*(1.-tip))
				var w=padpoint(o,tip-.25,a,r)+Vector3.UP*.00063
				var e=q+Vector3.UP*.00061
				strand(st,w-d,w+d,e-d*.57,e+d*.57,c0.lightened(.142),c0.lightened(.057))
func bloom(st:SurfaceTool,o:Vector3,f:float):
	var centre:=o+Vector3.UP*(.054*f)
	var phi:=rng.randf()*TAU
	for j in 3:
		var count=13-2*j
		var r:float=(.142-.034*j)*f
		var up:float=(.054+.021*j)*f
		for m in count:
			var theta:float=phi+j*.4+m*TAU/count+rng.randf_range(-.041,.041)
			var a:=Vector3(cos(theta),0.,sin(theta))
			var b:=Vector3(-sin(theta),0.,cos(theta))
			var left:=o
			var right:=o
			var mid:=o
			var top=Color(["f783a1","ea8fa7","ef82a2","fa98ad","f797b0"][rng.randi()%5]).srgb_to_linear()
			var ivory=Color("fff2df").srgb_to_linear()
			var len:float=r*rng.randf_range(.86,1.12)
			for k in 1+6:
				var u:float=(k+1.)/7.
				var width:=sin(pow(u,1.16)*PI)*(.034-j*.0031)*f
				var spine:=o+a*len*u+Vector3.UP*(.019+up*(.31*u+.69*u*u)+.016*sin(u*PI))*f
				var v:=Vector3.UP*(.011*f*sin(u*PI))
				var c0=ivory.lerp(top,pow(float(k)/7.,1.76))
				var c1=ivory.lerp(top,pow(u,1.76))
				strand(st,left,mid,spine-b*width+v,spine,c0,c1)
				strand(st,mid,right,spine,spine+b*width+v,c0,c1)
				left=spine-b*width+v
				right=spine+b*width+v
				mid=spine
	for i in 36:
		var a:float=TAU*float(i)*.38196
		var r:float=(.015+float(i)/36.*.011)*f
		var root=centre+Vector3(cos(a)*r,.011*f,sin(a)*r)
		var tip=root+Vector3(.006*cos(a),rng.randf_range(.013,.031),.006*sin(a))*f
		var b=Vector3(-sin(a),0.,cos(a))*.003*f
		var co=Color("ffb12b").srgb_to_linear()
		strand(st,root-b,root+b,tip-b*.41,tip+b*.41,co,Color("ffdf6b").srgb_to_linear())
	oval(props,centre+Vector3.UP*.007,Vector3(.018,.012,.018)*f,"fbbe47")
func streamers(st:SurfaceTool,d:Array):
	var hues=["799545","749049","9ca962","7c9d4c","90a443","9eae5c","bbc760","849e4a"]
	var previous:=Vector3.ZERO
	for q in d:
		var o=Vector3(q[0],q[1],q[2])
		if previous.distance_to(o)<.219 and previous.y>=o.y:
			var w1:=Vector3(.0039,0,0)
			var w2:=Vector3(0,0,.0039)
			var wood:=Color("697137").srgb_to_linear()
			strand(st,previous-w1,previous+w1,o-w1,o+w1,wood,wood)
			strand(st,previous-w2,previous+w2,o-w2,o+w2,wood,wood)
		previous=o
		var v=Vector3(q[3],q[4],q[5])-o
		var gain:=rng.randf_range(.73,1.025)
		var co=Color(hues[rng.randi()%8]).srgb_to_linear()*gain
		var l:=Vector3(v.z,.013,-v.x).normalized()
		var w:=.041*rng.randf_range(.59,1.0)
		var prev:Vector3=o
		var pl:Vector3=o
		var pr:Vector3=o
		var shade=co.darkened(.16)
		for i in 5:
			var u:float=(i+1.)/5.
			var curl:=Vector3.UP*(sin(u*PI)*.029)
			var spine:Vector3=o+v*u*gain+curl
			var rim:=sin(sqrt(u)*PI)*w
			var colour=co.lightened(.017*u)
			var right:Vector3=spine+l*rim*.67+curl*.11
			var left:Vector3=spine-l*rim*.67+curl*.145
			strand(st,pl,prev,left,spine,shade,colour)
			strand(st,prev,pr,spine,right,shade.darkened(.142),colour.darkened(.176))
			pl=left
			pr=right
			prev=spine
			shade=colour
func mist_drops():
	var mesh:=SphereMesh.new()
	mesh.radius=.016
	mesh.height=.043
	mesh.radial_segments=5
	mesh.rings=2
	var spray=mat("c4e2e8",.18).duplicate()
	spray.emission_enabled=true
	spray.emission=Color("a7cdd8")
	spray.emission_energy_multiplier=.471
	for i in 311:
		var n:=shape(props,mesh,spray,Vector3.ZERO)
		var a:float=float(i%19)*TAU/19.+rng.randf_range(-.027,.027)
		n.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		n.scale=Vector3.ONE*rng.randf_range(.36,1.21)
		glints.append([n,Vector3(cos(a),0.,sin(a))*rng.randf_range(1.52,2.48),rng.randf(),rng.randf_range(1.76,2.16)])
func smallgarden():
	var data:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://data/pond.json"))
	var pads:=SurfaceTool.new()
	var lotuses:=SurfaceTool.new()
	var green:=SurfaceTool.new()
	for s in [pads,lotuses,green]:s.begin(Mesh.PRIMITIVE_TRIANGLES)
	for record in data.pads:
		var c:=Vector3(record[0],rng.randf_range(.141,.149),record[1])
		broad(pads,c,float(record[2]))
		if record[3]>.5:bloom(lotuses,c+Vector3.UP*.01,rng.randf_range(.73,1.06))
	streamers(green,data.leaves)
	batch(pads,0.)
	batch(lotuses,1.)
	batch(green,2.)
	mist_drops()
func rippling(t:float):
	for m in plants:m.set_shader_parameter("second",t)
	for g in glints:
		var span:float=g[3]*2./4.905
		var u:=fposmod(t*1.03/span+g[2],1.)
		g[0].position=Vector3(-237.82,.156+.258*(1.-u)+4.905*u*(1.-u)*span*span,-99.13)+g[1]*u
