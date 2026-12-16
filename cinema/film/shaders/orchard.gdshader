shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
uniform float second=0.;
uniform float variety=0.;
varying vec3 location;
void vertex(){
	vec3 p=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	location=p;
	if (variety>1.5){
		float flex=smoothstep(.35,6.4,p.y);
		float a=dot(p.xz,vec2(.573,.368));
		float t=second*1.7;
		float gust=sin(a+t+p.y*.22)+.4*sin(.44*a-t*1.49);
		float small=sin(7.0*p.y-a*2.42+t*3.25);
		vec3 off=vec3(.036*gust,.009*sin(1.82*a+t*1.32),.018*gust+.01*small);
		VERTEX+=.92*(flex*off+vec3(.0053,.0054,.0029)*small);
	} else if(variety>.5) {
		float ripple=sin(dot(p.xz,vec2(1.52,1.82))+second*2.6);
		VERTEX.y+=.0036*ripple;
	} else {
		VERTEX.y+=.0021*sin(dot(p.xz,vec2(1.87,1.76))+second*2.6);
	}
}
void fragment(){
	if(dot(NORMAL,VIEW)<0.)NORMAL=-NORMAL;
	vec3 base=COLOR.rgb;
	float z=sin(location.y*41.+location.z*33.)*.042+sin(location.y*97.+location.x*23.)*.029;
	ALBEDO=base*(1.+z);
	BACKLIGHT=base*(variety>1.5?.23:.123);
	ROUGHNESS=variety>1.5?.633:.48;
	SPECULAR=variety>1.5?.18:.27;
	EMISSION=base*(variety<.5?.076:.163);
}
