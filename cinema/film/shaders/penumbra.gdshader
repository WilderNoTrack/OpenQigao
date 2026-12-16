shader_type spatial;
render_mode unshaded, blend_mix, depth_draw_never, cull_disabled;
uniform float amount=1.;
void fragment(){
	vec2 v=UV*2.-1.;
	float r=dot(v,v);
	ALBEDO=vec3(.036,.019,.007);
	ALPHA=amount*.91*(exp(-r*5.85)*.68+.32*exp(-r*32.))*(1.-smoothstep(.58,1.,r));
}
