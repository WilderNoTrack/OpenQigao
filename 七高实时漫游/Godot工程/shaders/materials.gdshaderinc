// Material indices match 制作工具/pack_scene.py. Local metres lock courses to the facade.
uniform sampler3D sky_grid : filter_linear, repeat_disable;
uniform sampler2D detail_map : filter_linear_mipmap_anisotropic, repeat_enable;
uniform float lightbox_energy : hint_range(0.0, 6.0) = 1.75;
#ifndef BODY_GLASS
#ifndef BODY_WATER
uniform sampler3D room_volume : filter_linear, repeat_disable;
uniform float room_shading : hint_range(0.0,1.0) = 1.0;
uniform float window_brightness : hint_range(0.0,2.0) = 1.0;
#endif
#endif
uniform float sky_mix : hint_range(0.0,1.0) = 1.0;
varying vec3 world_pos;
varying vec3 object_pos;
varying vec3 local_n;
varying flat float kind;

float cell_rand(vec2 p) {
	vec3 a=fract(p.xyx * vec3(.1031,.11369,.13787));
	a+=dot(a,a.yzx+19.19);
	return fract((a.x+a.y)*a.z);
}

void vertex(){
	world_pos = (MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	object_pos = VERTEX;
	local_n = NORMAL;
	kind = floor(COLOR.a*255.0+.5);
	COLOR.rgb = pow(COLOR.rgb,vec3(2.2));
}

// Distance-filtered mortar, with shallow normal detail only when the joint can be resolved.
vec4 course(vec2 p, vec2 pitch, float offset, float gap, vec2 footprint) {
	vec2 grid=p/pitch;
	grid.x+=mod(floor(grid.y),2.0)*offset;
	vec2 f=fract(grid);
	vec2 edge=min(f,1.-f)*pitch;
	vec2 aa=clamp(footprint*.56,vec2(.00024),pitch*.45);
	vec2 mask=1.-smoothstep(vec2(gap)-aa,vec2(gap)+aa,edge);
	vec2 range=1.-smoothstep(.18*pitch,.97*pitch,footprint);
	float joint=max(mask.x*range.x,mask.y*range.y);
	float variation=cell_rand(floor(grid))-.5;
	vec2 ridge = sign(f-.5)*range*(1.-smoothstep(vec2(gap),vec2(gap+.0055),edge));
	return vec4(joint,variation*min(range.x,range.y),ridge);
}

void fragment(){
	int k=int(kind)%64;
	vec3 nw=normalize((INV_VIEW_MATRIX*vec4(NORMAL,0.)).xyz);
	if (dot(NORMAL,VIEW)<0.) {
		NORMAL=-NORMAL;
		nw=-nw;
	}
	vec3 abs_n=abs(local_n);
	bool ground=abs_n.y>max(abs_n.x,abs_n.z);
	bool east=abs_n.x>abs_n.z;
	vec2 p=ground?object_pos.xz:vec2(east?object_pos.z:object_pos.x,object_pos.y);
	vec2 dp=max(fwidth(p),vec2(.00001));
	vec3 albedo=COLOR.rgb;
	float rough=UV.x;
	float metal=UV.y;
	vec3 vol=(world_pos+nw*.66-vec3(-388.,-2.5,-265.))/vec3(480.,40.,400.);
	vec2 ambient=texture(sky_grid,vol.xzy).rg;
	float open=clamp(ambient.r,0.,1.);
	float contact=clamp(ambient.g,0.,1.);
	float visibility=(.52+.48*open)*(.47+.53*contact);
	AO=mix(1.,visibility,sky_mix);
	AO_LIGHT_AFFECT=.13;
	float d=length(VERTEX);
	float micro=1.-smoothstep(17.,54.,d);
	float spec=.43;
#ifndef BODY_WATER
#ifndef BODY_GLASS
	if(k>=1 && k<=7) {
		vec2 size=vec2(.24,.065);
		float gap=.0035;
		float offset=.5;
		float spread=.39;
		float relief=.082;
		vec3 seam=vec3(.39,.244,.182);
		if (k==2){size=vec2(.235,.116);gap=.004;seam=albedo*.67;spec=.16;}
		if (k==3){size=vec2(.262,.193);gap=.009;offset=0.;seam=albedo*.43;relief=.19;}
		if (k==4){size=vec2(.31,20.);gap=.013;offset=0.;seam=albedo*.68;relief=.23;spread=.095;}
		if (k==5){size=vec2(.87,.49);gap=.004;offset=0.;seam=albedo*.53;spread=.13;}
		if (k==6){size=vec2(.233);gap=.009;offset=0.;seam=albedo*1.4;relief=.23;}
		if (k==7){size=vec2(1.5,.135);gap=.0032;offset=.54;seam=albedo*.41;spread=.22;}
		vec4 mark=course(p,size,offset,gap,dp);
		vec3 grain=texture(detail_map,p*.127).rgb-.5;
		vec3 fine=texture(detail_map,p*.71).rgb-.5;
		albedo*=1.+spread*mark.y;
		albedo=mix(albedo,seam,mark.x);
		albedo*=1.+(grain.x*.24+grain.g*.23+fine.g*.19+fine.b*.30)*((k==6)?.44:1.);
		rough=clamp(rough+fine.r*.16+mark.x*.065,.08,.99);
		if(micro>.002) {
			vec2 grad=mark.zw*relief+fine.gb*(k==6?.103:.047);
			vec3 bump=ground?vec3(grad.x,0.,grad.y):(east?vec3(0.,grad.y,grad.x):vec3(grad.x,grad.y,0.));
			NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*MODEL_NORMAL_MATRIX*bump*micro);
		}
	} else if ((k>=8 && k<=17) || k==22) {
		vec2 q=p;
		if(k==10)q*=vec2(.42,5.85);
		if(k==11)q*=vec2(4.32,.56);
		if(k==12)q*=.67;
		vec4 grain=texture(detail_map,q*.129)-.5;
		vec4 fine=texture(detail_map,q*.778)-.5;
		float str=(k==12||k==15||k==11||k==22)?1.0:((k==9)?.34:.58);
		albedo*=max(.38,1.+str*(grain.r*.54+grain.g*.46+fine.r*.29+fine.g*.38+fine.b*.48));
		if(k==12||k==22)albedo.g*=1.+.12*grain.a;
		if(k==12)albedo*=vec3(.74,.83,.83);
		if(k==12||k==11||k==13||k==14||k==17||k==22)spec=.145;
		if(micro>.002){
			vec2 grad=(fine.ga*.42+grain.bg*.27)*str;
			vec3 bump=ground?vec3(grad.x,0.,grad.y):(east?vec3(0.,grad.y,grad.x):vec3(grad.x,grad.y,0.));
			NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*MODEL_NORMAL_MATRIX*bump*micro);
		}
	} else if (k==18 || k==19) {
		// Slight variation in large panes prevents a perfectly uniform mirror.
		vec2 bend=texture(detail_map,p*.012).ra-.5;
		NORMAL=normalize(NORMAL+vec3(bend.x,bend.y,0.)*.034);
		rough=clamp(rough-.034,.095,.43);
		metal*=.88;
		albedo*=vec3(.85,.89,.99);
	} else if(k==20) {
		EMISSION=albedo*lightbox_energy;
	} else if(k==21) {
		// Broad-leaved canopy. A warm underside softens the backlit silhouettes.
		spec=.12;
		vec3 leaf=texture(detail_map,world_pos.xz*.082+world_pos.y*.045).rgb-.5;
		albedo*=vec3(.95,1.,.88)*(1.+.57*leaf.x+.45*leaf.y);
		BACKLIGHT=albedo*vec3(.30,.35,.15);
		EMISSION=albedo*(.064+.066*open);
		AO=mix(.56,1.,visibility);
	}
	if(kind>63.0 && k!=20 && d<32.0){
		bool study=kind<128.;
		vec3 org=study?vec3(-4.2,-4.8,-.122):vec3(-2.16,-3.71,-.111);
		vec3 span=study?vec3(8.4,9.6,4.08):vec3(4.32,7.42,3.52);
		vec3 local=object_pos + (study?.081:.059)*normalize(local_n);
		vec3 uvw=(vec3(local.x,-local.z,local.y)-org)/span;
		uvw.z=clamp(uvw.z,.008,.992)*.5+(study?0.:.5);
		vec2 gi=texture(room_volume,uvw).rg;
		float weight=room_shading*(1.-smoothstep(22.,32.,d));
		float occult=smoothstep(.17,.88,gi.r);
		float nearwindow=gi.g*window_brightness;
		// Modulate diffuse bounce under seats. Keep the bright patch at the opening
		// in object space, so that it travels with the independently rotated room.
		float form=.64+.43*occult;
		albedo*=mix(1.,form,weight);
		vec3 skylit=albedo*vec3(.88,.983,1.09)*(nearwindow*.52*occult);
		EMISSION+=weight*skylit;
		AO*=mix(1.,.69+.31*occult,weight);
		SPECULAR=.4;
	}
#else
	float rim=pow(clamp(1.-abs(dot(NORMAL,VIEW)),0.,1.),3.);
	float alpha=k==26?.085:(k==27?.17:(k==25?.39:.285));
	ALPHA=alpha+(.62-alpha)*rim;
	if(k==28){
		// Keep the glass nearly clear in the room and show the cool sky on distant elevations.
		float fogged=smoothstep(8.,25.,length(VERTEX));
		ALPHA=mix(.095+.32*rim,.968+.02*rim,fogged);
		albedo=mix(albedo,vec3(.084,.146,.185),fogged);
	}
	rough=max(.066,rough*.73);
	spec=.58;
#endif
#else
	vec2 uv=world_pos.xz;
	vec2 a=texture(detail_map,uv*vec2(.069,.268)+TIME*vec2(.004,-.006)).ra-.5;
	vec2 b=texture(detail_map,uv.yx*vec2(.18,.061)+TIME*vec2(-.006,.013)).ga-.5;
	vec3 ripple=vec3((a.x+.41*b.y)*.17,0.,(a.y+.6*b.x)*.27);
	NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*ripple);
	albedo*=vec3(.58,.82,.78)*(1.+a.x*.3+b.x*.28);
	rough=.139;
	metal=.254;
	spec=.64;
#endif
	ALBEDO=albedo;
	ROUGHNESS=rough;
	METALLIC=metal;
	SPECULAR=spec;
}
