// Material indices match 制作工具/pack_scene.py. Local metres lock courses to the facade.
uniform sampler3D sky_grid : filter_linear, repeat_disable;
uniform sampler2D detail_map : filter_linear_mipmap_anisotropic, repeat_enable;
uniform float lightbox_energy : hint_range(0.0, 6.0) = 1.75;
uniform float sky_mix : hint_range(0.0,1.0) = 1.0;
uniform float second=0.0;
uniform float evening=0.0;
uniform float breeze=1.;
uniform bool drone_view=false;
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
	if(second>=4.5 && second<15.0 && abs(world_pos.x+182.6)<1.81 && abs(world_pos.z-96.37)<1.956 && world_pos.y>.082 && world_pos.y<.697 && (kind==21. || (COLOR.r>COLOR.g*1.05 && world_pos.y>.132))){
		VERTEX-=transpose(MODEL_NORMAL_MATRIX)*vec3(0.,.563,0.);
	}
	if((second<4.5 || (second>=81. && second<85.5)) && world_pos.x>-236.6 && world_pos.x<-217.8 && world_pos.z>-104.78 && world_pos.z<-100.87 && world_pos.y<.31 &&
			(distance(COLOR.rgb,vec3(.322,.506,.255))<.025 || distance(COLOR.rgb,vec3(.914,.635,.667))<.025)){
		VERTEX-=transpose(MODEL_NORMAL_MATRIX)*vec3(0.,.73,0.);
	}
	// The original exhibit has fixed orange and ivory carp. Replace these in the water-court shot.
	if (second>=36.0 && second<39.0 && kind==0. && world_pos.y>.115 && world_pos.y<.183 &&
		abs(world_pos.x+206.)<5.36 && abs(world_pos.z+43.)<4.57 && COLOR.r>.73 &&
		(COLOR.g<.29 || COLOR.g>.85)) {
		VERTEX+=transpose(MODEL_NORMAL_MATRIX)*vec3(0.,-.36,0.);
	}
	if (kind==21.0 || kind==22.0) {
		float flex=smoothstep(.35,6.4,world_pos.y);
		float a=dot(world_pos.xz,vec2(.573,.368));
		float t=second*1.7;
		float gust=sin(a+t+world_pos.y*.22)+.4*sin(.44*a-t*1.49);
		float small=sin(7.0*world_pos.y-a*2.42+t*3.25);
		vec3 off=vec3(.036*gust,.009*sin(1.82*a+t*1.32),.018*gust+.01*small);
		off=breeze*(flex*off+vec3(.0053,.0054,.0029)*small);
		VERTEX+=transpose(MODEL_NORMAL_MATRIX)*off;
		world_pos+=off;
	}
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
	int k=int(kind);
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
		if(drone_view && k==3){
			float tile_fade=smoothstep(38.,132.,d);
			mark*=1.-tile_fade;
			albedo*=vec3(.835,.856,.88);
			float cloudy=texture(detail_map,world_pos.xz*.028).r;
			albedo*=.875+cloudy*.236;
		}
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
		vec2 cell=floor(world_pos.xz*.398)+vec2(floor((world_pos.y-.65)/4.12)*2.87);
		vec3 warm=vec3(.82,.38,.118);
		float lit=smoothstep(.5,.76,cell_rand(cell));
		EMISSION=warm*evening*(.044+.845*lit)*(.55+.45*open);
	} else if(k==20) {
		EMISSION=albedo*lightbox_energy;
	} else if(k==21) {
		if((second<4.5 || (second>=81. && second<85.5)) && world_pos.x>-225.9 && world_pos.x<-214.1 && world_pos.z>-106.2 && world_pos.z<-99.23 && world_pos.y<5.94 && world_pos.y>.34)discard;
		// Broad-leaved canopy. A warm underside softens the backlit silhouettes.
		spec=.12;
		vec3 leaf=texture(detail_map,world_pos.xz*.082+world_pos.y*.045).rgb-.5;
		if(drone_view){
			float patch=texture(detail_map,world_pos.xz*.038).g;
			albedo*=vec3(.52,.616,.59)*(.778+patch*.38);
			float lower_canopy = smoothstep(366.,472.,d);
			albedo*=mix(vec3(1.),vec3(.39,.49,.5),lower_canopy);
			albedo*=.65+smoothstep(.5,14.,world_pos.y)*.45;
		}
		albedo*=vec3(.95,1.,.88)*(1.+.57*leaf.x+.45*leaf.y);
		BACKLIGHT=albedo*vec3(.30,.35,.15);
		EMISSION=albedo*(.064+.066*open);
		AO=mix(.56,1.,visibility);
	}
#else
	float rim=pow(clamp(1.-abs(dot(NORMAL,VIEW)),0.,1.),3.);
	float alpha=k==26?.085:(k==27?.17:(k==25?.39:.285));
	ALPHA=alpha+(.62-alpha)*rim;
	rough=max(.066,rough*.73);
	spec=.58;
#endif
#else
	vec2 uv=world_pos.xz;
	vec2 a=texture(detail_map,uv*vec2(.069,.268)+second*vec2(.004,-.006)).ra-.5;
	vec2 b=texture(detail_map,uv.yx*vec2(.18,.061)+second*vec2(-.006,.013)).ga-.5;
	float range0=distance(uv,vec2(-237.82,-99.13));
	float wave=sin(range0*23.4-second*9.02)*exp(-.196*abs(range0-2.28));
	a+=wave*normalize(uv-vec2(-237.82,-99.13))*.149;
	vec3 ripple=vec3((a.x+.41*b.y)*.164,0.,(a.y+.6*b.x)*.21);
	NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*ripple);
	albedo*=vec3(.40,.755,.747)*(1.+a.x*.3+b.x*.28);
	rough=.107;
	metal=.254;
	spec=.64;
#endif
	ALBEDO=albedo;
	ROUGHNESS=rough;
	METALLIC=metal;
	SPECULAR=spec;
}
