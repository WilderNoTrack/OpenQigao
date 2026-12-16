shader_type sky;
// A light cloud layer above the Chengdu basin. Static radiance except on time changes.
uniform sampler2D cloud : filter_linear_mipmap, repeat_enable;
uniform vec3 horizon = vec3(.92,1.06,1.29);
uniform vec3 zenith = vec3(.13,.365,.94);
uniform vec3 sun_tint = vec3(1.0,.95,.78);
uniform vec3 clouds = vec3(1.42,1.47,1.58);
uniform vec3 lower = vec3(.37,.34,.29);
uniform vec3 towards_sun=vec3(.53,.78,.36);
uniform float cloud_cover=.59;
void sky() {
	vec3 d=EYEDIR;
	float y=max(.0,d.y);
	vec3 col=mix(horizon,zenith,pow(y,.52));
	float s=max(0.,dot(d,normalize(towards_sun)));
	if(d.y>.012){
		vec2 p=.036*d.xz/(y+.032);
		vec4 soft=texture(cloud,p+vec2(.17,.42));
		vec4 sharp=texture(cloud,p*2.86+vec2(.218,.53));
		float n=dot(soft,vec4(.63,.17,.01,.19))+.185*(sharp.r-.5)+.08*(sharp.a-.5);
		float cover=smoothstep(cloud_cover-.15,cloud_cover+.116,n)*smoothstep(.027,.215,y);
		col=mix(col,clouds*(.84+.4*soft.a+.096*sharp.g),cover*.93);
	}
	col+=sun_tint*(pow(s,10.)*.208+pow(s,212.)*.65+pow(s,905.)*.88+smoothstep(.999905,.999935,s)*7.8);
	col=mix(lower,col,smoothstep(-.29,.005,d.y));
	COLOR=col;
}
