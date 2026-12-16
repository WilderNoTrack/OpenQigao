shader_type spatial;
varying vec3 local;
void vertex(){local=VERTEX/.122;}
float h(vec3 p){
	p=fract(p*vec3(.1031,.1030,.0973));
	p+=dot(p,p.yzx+33.33);
	return fract((p.x+p.y)*p.z);
}
void fragment(){
	vec3 p=normalize(local);
	float channel=min(abs(p.z),abs(p.x));
	channel=min(channel,abs(abs(p.y)-(.36+.296*p.z*p.z+.116*p.x*p.z)));
	float aa=fwidth(channel)*.61;
	float groove=1.-smoothstep(.019-aa,.023+aa,channel);
	vec3 rel=p*86.;
	float grain=h(floor(rel))-.5;
	float bump=length(fract(rel)-.5);
	vec3 base=mix(vec3(.573,.115,.016),vec3(.546,.084,.009),step(0.,p.z*p.x));
	ALBEDO=mix(base*(1.+.28*grain-.15*bump),vec3(.008,.004,.004),groove);
	ROUGHNESS=.61+.076*grain+.15*groove;
	SPECULAR=.26;
	NORMAL=normalize(NORMAL+(1.-groove)*.105*vec3(grain,bump-.5,0.));
}
