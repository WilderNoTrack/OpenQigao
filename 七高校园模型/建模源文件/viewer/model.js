import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
const $=s=>document.querySelector(s)
const V=(...a)=>new T.Vector3(...a)
const clamp=T.MathUtils.clamp
const day=0xe6eff1
const top=new T.Color(0x93bad8), low=new T.Color(0xe4edf0)
T.Object3D.DEFAULT_UP.set(0,0,1)
export async function decompress(){
 const s=$('#packet'),bytes=atob(s.textContent.trim())
 s.remove()
 const b=new Uint8Array(bytes.length)
 for(let i=0;i<b.length;i++) b[i]=bytes.charCodeAt(i)
 const stream=new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))
 const raw=await new Response(stream).arrayBuffer()
 const n=new DataView(raw).getUint32(0,true)
 const m=JSON.parse(new TextDecoder().decode(new Uint8Array(raw,4,n)))
 return {m,raw,start:4+n}
}
function surface(type){
 const params={side:T.DoubleSide,vertexColors:true}
 const m=type===1||type===2||type===3||type===4?
 new T.MeshPhongMaterial({...params,shininess:[0,36,72,53,80][type],specular:[0,0x495759,0x90adbd,0x7c9fb0,0x9ddce8][type],transparent:type===3,opacity:type===3?.48:1,depthWrite:type!==3}):
 new T.MeshLambertMaterial(params)
 if(type===6)m.emissive.set(0xfaf3da)
 if(type===5)m.emissive.set(0x0b110b)
 if(type===3)m.forceSinglePass=true
 if([7,8,9,2,4].includes(type)){
  m.customProgramCacheKey=()=>'campus'+type
  m.onBeforeCompile=shader=>{
   shader.vertexShader='varying vec2 masonry;\n'+shader.vertexShader.replace('#include <begin_vertex>',`
    #include <begin_vertex>
    vec3 axis=abs(normal);
    masonry=axis.z>max(axis.x,axis.y)?position.xy:vec2(axis.x>axis.y?position.y:position.x,position.z);
   `)
   let code=''
   if(type>=7){
    const scale=type===7?'vec2(.24,.069)':type===8?'vec2(.26,.185)':'vec2(.228,.117)'
    code=`
    vec2 p=masonry/${scale};
    vec2 aa=max(fwidth(p),vec2(.0001));
    ${type!==8?'p.x+=.5*mod(floor(p.y),2.);':''}
    vec2 seam=abs(fract(p)-.5);
    vec2 lines=smoothstep(vec2(.474,.447)-aa*.57,vec2(.474,.447)+aa*.57,seam);
    float fade=1.-smoothstep(.28,1.6,max(aa.x,aa.y));
    float hash=fract(sin(dot(floor(p),vec2(12.9898,78.233)))*43758.5453);
    diffuseColor.rgb*=mix(1.,.88+hash*.23,fade);
    diffuseColor.rgb=mix(diffuseColor.rgb,${type===7?'vec3(.39,.24,.175)':type===8?'vec3(.043,.043,.044)':'vec3(.412,.355,.284)'},max(lines.x,lines.y)*fade*.56);
    `
   }else if(type===2)code=`
    float sky=clamp(normalize(vViewPosition).y*.78+.31,.0,.78);
    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.21,.34,.44),sky*.49);
   `
   else if(type===4)code=`
    vec2 p=masonry;
    float ripple=.4*sin(p.x*11.2+sin(14.*p.y))+.48*sin(p.x*8.+p.y*9.8);
    diffuseColor.rgb*=1.+.084*ripple;
   `
   shader.fragmentShader='varying vec2 masonry;\n'+shader.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n'+code)
  }
 }
 return m
}
const align4=x=>(x+3)&~3
const material=[0,1,2,3,4,5,6,7,8,9].map(surface)
const srgb=new Float32Array(256)
for(let i=0;i<256;i++)srgb[i]=T.ColorManagement.toWorkingColorSpace(new T.Color(i/255,0,0),T.SRGBColorSpace).r
function build(data,scene,progress){
 const {m,raw,start}=data,geometryCache=new Map(),layers=new Map(),pieces=[]
 const compose=new T.Object3D()
 function unpack([at,n,j,size,type]){
  if(geometryCache.has(at))return geometryCache.get(at)
  let offset=start+at
  const pos=new Float32Array(raw,offset,n*3)
  offset+=n*12
  const normals=new Int8Array(raw,offset,n*3)
  offset+=align4(n*3)
  const color=new Uint8Array(raw,offset,n*3)
  offset+=align4(n*3)
  const linear=new Float32Array(n*3)
  for(let k=0;k<linear.length;k++)linear[k]=srgb[color[k]]
  const idx=size===4?new Uint32Array(raw,offset,j):new Uint16Array(raw,offset,j)
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.BufferAttribute(pos,3))
  geo.setAttribute('normal',new T.BufferAttribute(normals,3,true))
  geo.setAttribute('color',new T.BufferAttribute(linear,3))
  geo.setIndex(new T.BufferAttribute(idx,1))
  geo.computeBoundingSphere()
  geometryCache.set(at,geo)
  return geo
 }
 for(const [zone,key,batches,items] of m.b){
  if(!layers.has(zone)){
   const g=new T.Group()
   g.name=m.a.find(n=>parseInt(n)===zone)
   layers.set(zone,g);scene.add(g)
  }
  for(const batch of batches){
   const typ=batch[4],geo=unpack(batch),mat=material[typ]
   const part=items.length>1?new T.InstancedMesh(geo,mat,items.length):new T.Mesh(geo,mat)
   part.name=key;part.userData.zone=zone
   for(let i=0;i<items.length;i++){
    const [x,y,z,r,sx,sy,sz]=items[i]
    compose.position.set(x,y,z);compose.rotation.set(0,0,r);compose.scale.set(sx,sy,sz);compose.updateMatrix()
    if(part.isInstancedMesh)part.setMatrixAt(i,compose.matrix)
    else part.applyMatrix4(compose.matrix)
   }
   if(part.isInstancedMesh)part.computeBoundingSphere()
   part.receiveShadow=typ!==3;part.castShadow=typ!==3&&typ!==6
   part.matrixAutoUpdate=false;part.updateMatrix()
   layers.get(zone).add(part);pieces.push(part)
  }
 }
 return {layers,pieces}
}
const tagdata=[
 [2,'明德楼',-183,21,29],[55,'格致楼',-200,65,29],[5,'盛安街南门',-183,-94,5],
 [7,'芙蓉书院',-310,8,23],[63,'子云书院',-247,-24,24],[62,'墨池书院',-311,-62,24],
 [25,'知辛堂',-310,93,18],[24,'国际交流中心',-306,170,34],[54,'含章楼',-153,134,26],
 [22,'毓秀苑',-225,146,27],[27,'曦园',-233,96,8],[17,'体育馆',-72,107,22],
 [78,'红旗连锁',-251,149,6],[80,'舞东风',-125.21,130.86,6],
 [16,'篮球场',-78,24,5],[15,'田径场',0,3,2],[19,'博雅楼',-97,-59,22],
 [12,'图书馆水庭',-206,42,17],[31,'林荫大道',-311,51,5],[30,'墨池',-247,-73,3]
]
export class World{
 constructor(data,select,tip,gl){
  this.tip=tip;this.cams=data.m.c;this.scene=new T.Scene()
  const renderer=this.renderer=new T.WebGLRenderer({context:gl,canvas:gl.canvas,antialias:true,powerPreference:'high-performance',logarithmicDepthBuffer:true,alpha:false,preserveDrawingBuffer:false})
  const canvas=this.canvas=renderer.domElement
  $('#stage').appendChild(canvas)
  renderer.setClearColor(day)
  renderer.outputColorSpace=T.SRGBColorSpace
  renderer.shadowMap.enabled=true;renderer.shadowMap.autoUpdate=false;renderer.shadowMap.type=T.PCFSoftShadowMap
  this.muted=renderer.capabilities.maxTextureSize<4096
  this.scene.fog=new T.FogExp2(day,.000245)
  this.ps=new T.PerspectiveCamera(31,1,.08,3500)
  this.or=new T.OrthographicCamera(-316,316,200,-200,.08,3500)
  this.camera=this.ps
  this.sky=new T.HemisphereLight(0xf7fbff,0xbcb5a3,1.97)
  this.bounce=new T.DirectionalLight(0xd7ebff,.42);this.bounce.position.set(-72,64,35)
  this.sun=new T.DirectionalLight(0xffefd8,2.32)
  this.sun.castShadow=true;this.sun.shadow.mapSize.setScalar(this.muted?2048:4096)
  this.sun.shadow.radius=2;this.sun.shadow.normalBias=.065;this.sun.shadow.bias=-.00021
  this.scene.add(this.sun,this.sun.target,this.sky,this.bounce)
  const plate=new T.Mesh(new T.PlaneGeometry(8800,8800),new T.ShadowMaterial({opacity:.19,color:0x273c49}))
  plate.receiveShadow=true;plate.position.z=-4.4;this.scene.add(plate)
  const result=build(data,this.scene)
  this.layers=result.layers;this.pieces=result.pieces
  this.trees=true;this.shadows=true;this.tags=false;this.mode='orbit'
  this.controls=new OrbitControls(this.ps,canvas)
  this.controls.maxPolarAngle=Math.PI*.496;this.controls.minDistance=.82;this.controls.maxDistance=1430
  this.controls.zoomSpeed=1.19;this.controls.screenSpacePanning=true
  this.controls.minZoom=.42;this.controls.maxZoom=72
  this.controls.enableDamping=false
  this.controls.addEventListener('change',()=>this.queue())
  this.keys=new Set();this.tagsList=tagdata.map(([n,name,...p])=>{
   const b=document.createElement('button')
   b.className='label';b.textContent=name;b.hidden=true;b.onclick=()=>select(n)
   $('#labels').appendChild(b)
   return [b,V(...p)]
  })
  this.pos=V();this.target=V()
  this.last=0;this.walkYaw=0;this.walkPitch=0;this.drag=null
  canvas.addEventListener('dblclick',e=>this.focus(e))
  canvas.addEventListener('contextmenu',e=>e.preventDefault())
  canvas.addEventListener('pointerdown',e=>{
   if(this.mode!=='walk')return
   this.drag=e.pointerId;canvas.setPointerCapture(this.drag);this.begin=[e.clientX,e.clientY]
  })
  canvas.addEventListener('pointermove',e=>{
   if(this.mode!=='walk'||this.drag!==e.pointerId)return
   const dx=e.clientX-this.begin[0],dy=e.clientY-this.begin[1];this.begin=[e.clientX,e.clientY]
   this.walkYaw-=dx*.0039;this.walkPitch=clamp(this.walkPitch-dy*.0039,-1.545,1.545)
   this.look();this.queue()
  })
  for(let e of ['pointercancel','lostpointercapture','pointerup'])canvas.addEventListener(e,()=>this.drag=null)
  canvas.addEventListener('wheel',e=>{
   if(this.mode!=='walk')return
   if(!this.guided)this.advance(-Math.sign(e.deltaY)*1.25)
  },{passive:true})
  window.addEventListener('blur',()=>{this.keys.clear();this.drag=null})
 }

 shadowBox(){
  const p=this.camera.position,small=p.z<50&&this.mode!=='align'
  const u=small?(this.mode==='walk'?92:104):342
  const to=small?this.controls.target.clone():V(-150,54,8)
  if(small)to.lerp(p,.44)
  this.shadowCenter=to.clone()
  to.z=small?6:1
  this.sun.position.copy(to).add(V(.49,-.67,1.12).multiplyScalar(367))
  this.sun.target.position.copy(to)
  Object.assign(this.sun.shadow.camera,{left:-u,right:u,bottom:-u,top:u,near:22,far:990})
  this.sun.shadow.normalBias=small?.019:.084
  this.sun.shadow.camera.updateProjectionMatrix()
  this.renderer.shadowMap.needsUpdate=true
 }
 setFrame(n,mode){
  this.mode=mode;this.index=n
  const spec=this.spec=this.cams[n-1]
  const p=V(...spec.pos),t=V(...spec.target)
  const ortho=spec.ortho&&mode==='orbit'
  this.camera=ortho?this.or:this.ps
  this.controls.object=this.camera;this.camera.zoom=1
  this.camera.position.copy(p)
  this.camera.quaternion.fromArray(spec.q)
  this.controls.target.copy(t)
  this.controls.maxPolarAngle=p.z<40?Math.PI*.913:Math.PI*.488
  this.controls.enabled=mode==='orbit'
  if(mode==='walk')this.startWalk()
  if(mode==='orbit')this.controls.update()
  this.keys.clear()
  this.shadowBox();this.resize()
 }
 startWalk(){
  const dir=this.camera.getWorldDirection(V())
  this.walkPitch=Math.asin(clamp(dir.z,-.9999,.9999))
  this.walkYaw=Math.atan2(-dir.x,dir.y)
  this.controls.enabled=false
 }
 changeMode(mode){
  if(mode===this.mode)return
  if(mode==='walk'){
   const ortho=this.camera===this.or
   if(ortho){this.setFrame(5,'walk');return}
   this.startWalk()
  }else if(mode==='orbit'){
   if(this.mode==='walk'){
    const dir=this.camera.getWorldDirection(V())
    this.controls.target.copy(this.camera.position).addScaledVector(dir,Math.min(36,Math.max(4,this.camera.position.z*.74)))
    this.controls.maxPolarAngle=this.camera.position.z<41?Math.PI*.956:Math.PI*.494
   }
   this.controls.enabled=true;this.controls.update()
  }
  this.mode=mode;this.keys.clear();this.resize()
 }
 resize(){
  let w=innerWidth,h=innerHeight,x=0,y=0,offset=0
  const d=$('#dock'),top=innerWidth<=760&&innerHeight>530?111:88
  const portrait=innerWidth<=760&&innerHeight>530
  const bottom=d.offsetHeight+18+(portrait&&this.mode!=='align'&&$('#tools').offsetHeight?60:0)
  if(this.mode==='align'){
   const avail=innerHeight-top-bottom-8
   w=Math.max(4,Math.min(innerWidth,avail*16/9));h=w*9/16
   x=(innerWidth-w)/2;y=top+(avail-h)/2+4
  }else if(this.camera.position.z>52&&this.mode==='orbit'&&!$('#app').classList.contains('minimal')){
   offset=(bottom-top)*.45
  }
  for(let el of [$('#stage'),$('#align')]){
   Object.assign(el.style,{width:w+'px',height:h+'px',left:x+'px',top:y+'px'})
  }
  this.renderer.setPixelRatio(Math.min(Math.max(devicePixelRatio||1,1.48),Math.sqrt(3700000/(w*h)),2.1))
  this.renderer.setSize(Math.floor(w),Math.floor(h),false)
  this.aspect=w/h
  const spec=this.spec
  const rectified=this.mode==='align',bird=this.mode==='orbit'&&this.camera.position.z>50
  const aspect=rectified?16/9:this.aspect
  if(this.camera===this.or){
   const half=Math.max(267,201*aspect*Math.max(1,h/Math.max(125,h-bottom-top+54)))
   Object.assign(this.or,{left:-half,right:half,top:half/aspect,bottom:-half/aspect})
   this.or.setViewOffset(w,h,0,offset,w,h)
  }else{
   const focus=rectified?spec.lens:this.mode==='walk'?22:spec.lens
   let fov=2*Math.atan(18/focus/(rectified?16/9:Math.min(aspect,1.6)))
   let sh=spec.shift||0
   if(!rectified){
    if(bird){
     const margin=(innerWidth>760?1.046:.965)*clamp((h-top-bottom+72)/h,.46,1)
     const fit=Math.min(1.124*aspect/1.6,margin)
     if(this.index===1||this.index===34)fov=2*Math.atan(18/focus/1.6/Math.max(.22,fit))
     else if(this.index!==36)fov=2*Math.atan(18/focus/Math.min(aspect,1.6))
    }else fov=2*Math.atan(18/focus/clamp(aspect,1.02,1.73))
   }
   this.ps.fov=clamp(T.MathUtils.radToDeg(fov),13,106)
   this.ps.aspect=aspect
   this.ps.clearViewOffset()
   if(!rectified){
    if(this.mode==='walk')sh=0
    const eff=18/focus/Math.tan(fov/2)*h
    if(offset||sh)this.ps.setViewOffset(w,h,0,offset-sh*eff,w,h)
   }
  }
  this.camera.updateProjectionMatrix();this.queue()
 }
 look(){
  const a=this.walkYaw,p=this.walkPitch
  const dir=V(-Math.sin(a)*Math.cos(p),Math.cos(a)*Math.cos(p),Math.sin(p))
  this.camera.lookAt(this.camera.position.clone().add(dir))
 }
 advance(d){
  const dir=this.camera.getWorldDirection(V())
  this.camera.position.addScaledVector(dir,d)
  this.camera.position.z=clamp(this.camera.position.z,-3.21,1100)
  this.queue()
 }
 step(dt){
  if(!this.keys.size||this.mode!=='walk'||this.guided)return
  const k=this.keys,p=this.camera.position
  const f=(k.has('KeyW')?1:0)-(k.has('KeyS')?1:0)
  const s=(k.has('KeyD')?1:0)-(k.has('KeyA')?1:0)
  const u=(k.has('KeyE')?1:0)-(k.has('KeyQ')?1:0)
  const a=this.walkYaw,v=Math.max(3.57,p.z*.25)*dt*(k.has('ShiftLeft')||k.has('ShiftRight')?3.75:1)
  p.x+=(-f*Math.sin(a)+s*Math.cos(a))*v
  p.y+=(f*Math.cos(a)+s*Math.sin(a))*v
  p.z=clamp(p.z+u*v*.82,-3.21,1190)
  if(p.distanceTo(this.shadowCenter)>57&&p.z<52){
   this.controls.target.copy(p);this.shadowBox()
  }
  this.queue()
 }
 focus(e){
  if(this.mode!=='orbit')return
  const ray=new T.Raycaster()
  ray.setFromCamera({x:e.clientX/innerWidth*2-1,y:1-e.clientY/innerHeight*2},this.camera)
  const hit=ray.intersectObjects(this.pieces.filter(o=>o.parent.visible&&![15,16,23].includes(o.userData.zone)),false)[0]
  if(!hit)return
  const t=hit.point
  if(this.camera===this.or){
   const delta=t.clone().sub(this.controls.target)
   this.camera.position.add(delta);this.camera.zoom=clamp(this.camera.zoom*2,1,55)
   this.camera.updateProjectionMatrix()
  }else this.camera.position.lerp(t,.43)
  this.controls.target.copy(t);this.controls.update()
  this.shadowBox();this.queue()
 }
 zoom(k){
  if(this.mode==='walk')return this.advance(k>0?2:-2)
  if(this.camera===this.or){
   this.camera.zoom=clamp(this.camera.zoom*(k>0?1.25:.8),.42,72)
   this.camera.updateProjectionMatrix()
  }else this.camera.position.lerp(this.controls.target,k>0?.24:-.29)
  this.controls.update();this.queue()
 }
 toggle(what){
  if(what==='trees'){
   this.trees=!this.trees
   for(const n of [15,16,23])if(this.layers.has(n))this.layers.get(n).visible=this.trees
   this.renderer.shadowMap.needsUpdate=true
  }
  if(what==='shadows'){
   this.shadows=!this.shadows;this.renderer.shadowMap.enabled=this.shadows;this.renderer.shadowMap.needsUpdate=true
  }
  if(what==='tags')this.tags=!this.tags
  this.queue()
 }
 queue(){
  if(this.waiting)return
  this.waiting=requestAnimationFrame(t=>this.paint(t))
 }
 paint(t){
  this.waiting=0
  const dt=Math.min((t-this.last)/1000,.11)
  this.last=t;this.step(dt)
  const c=this.camera,pos=c.position
  const h=clamp((pos.z-25)/78,0,1)
  this.renderer.setClearColor(top.clone().lerp(low,.57).lerp(new T.Color(day),h))
  this.scene.fog.density=.000245+(1-h)*.00073
  const indoors=[8,14,17,20,21,23,26,46,47,48,56,57,64,69,71,74,79,81,82,83,84,89,91,92,95,97,98,99,105,109,110,111,112,113,114,115,116].includes(this.index)&&pos.z<24
  this.sky.intensity=indoors?3.22:this.mode==='walk'?2.26:1.95
  this.sun.intensity=indoors?1.37:2.411;this.bounce.intensity=indoors?.656:.34
  if(this.mode==='orbit'&&this.shadowCenter&&pos.z<40&&this.controls.target.distanceTo(this.shadowCenter)>61)this.shadowBox()
  this.renderer.render(this.scene,c)
  const dir=c.getWorldDirection(V())
  $('#needle').setAttribute('transform','rotate('+T.MathUtils.radToDeg(-Math.atan2(dir.x,dir.y))+' 34 34)')
  const allow=this.tags&&pos.z>28&&this.mode==='orbit'
  const used=[]
  for(const [el,p] of this.tagsList){
   if(!allow){el.hidden=true;continue}
   const r=p.clone().project(c)
   const x=(r.x+1)*innerWidth/2,y=(1-r.y)*innerHeight/2
   let hide=(r.z>1||r.z<-1||x<45||x>innerWidth-52||y<104||y>innerHeight-$('#dock').offsetHeight-30)
   if(used.some(([x0,y0])=>Math.abs(x0-x)<(innerWidth<740?67:87)&&Math.abs(y0-y)<36))hide=true
   el.hidden=hide
   if(!hide){
    used.push([x,y]);el.style.left=x+'px';el.style.top=(y-10)+'px'
   }
  }
  this.canvas.dataset.frame=String(this.index)
 }
}
