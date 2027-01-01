/* Eye-height preview on each checked polyline. No camera position outside the model is fetched. */
const $=s=>document.querySelector(s)
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x))
export function createTour(world,tracks,go,state){
 if(!world||!tracks?.length)return null
 const ui=$('#trip'),choose=$('#paths'),button=$('#routeBtn'),bar=$('#pathSeek'),play=$('#pathPlay')
 const app=$('#app')
 let active=null,origin=null,at=0,dist=[],end=0,playing=false,prev=0,raf=0
 button.hidden=false
 tracks.forEach(({label},i)=>choose.add(new Option(String(i+1).padStart(2,'0')+'　'+label,i)))
 function point(s){
  const t=clamp(s,0,end),p=active.points
  if(p.length===1)return p[0].slice()
  let a=0,b=dist.length-1
  while(b-a>1){const j=(a+b)>>1;if(dist[j]>t)b=j;else a=j}
  const span=dist[b]-dist[a],f=span>0?(t-dist[a])/span:0
  return p[a].map((v,k)=>v+(p[b][k]-v)*f)
 }
 function seek(t){
  if(!active)return
  at=clamp(t,0,end)
  const [x,y,z]=point(at),l=point(at-.79),r=point(at+1.03)
  const dx=r[0]-l[0],dy=r[1]-l[1],dz=r[2]-l[2]
  world.camera.position.set(x,y,z+1.569)
  world.walkYaw=Math.atan2(-dx,dy)
  world.walkPitch=clamp(Math.atan2(dz,Math.hypot(dx,dy))*.71-.123,-.34,.29)
  world.look();world.queue()
  bar.value=Math.round(at*100)
  const label=at.toFixed(1)+' / '+end.toFixed(1)+' m'
  $('#pathDist').textContent=label;bar.setAttribute('aria-valuetext',label)
  if(at>=end)pause()
 }
 function tick(now){
  if(!playing||!active)return
  const dt=Math.min(.11,(now-prev)/1000)
  prev=now
  seek(at+dt*1.79)
  if(playing)raf=requestAnimationFrame(tick)
 }
 function pause(){
  playing=false;cancelAnimationFrame(raf);play.textContent='前进'
  play.setAttribute('aria-label','开始行走');play.classList.remove('play')
 }
 function toggle(){
  if(!active)return
  if(playing)return pause()
  if(at>=end-.001)seek(0)
  playing=true;prev=performance.now();raf=requestAnimationFrame(tick)
  play.textContent='暂停';play.classList.add('play');play.setAttribute('aria-label','暂停行走')
 }
 function clear(){
  if(!active)return
  pause();active=null;origin=null;world.guided=false
  ui.hidden=true;app.classList.remove('guided')
 }
 function finish(){
  if(!origin)return
  const {idx,mode}=origin
  clear();go(idx,mode)
 }
 function begin(id){
  const start=origin||state(),route=tracks[id]
  if(!route?.points?.length)return
  const index=route.frames.includes(start.idx)?start.idx:route.frames[0]
  go(index,'walk');origin=start;active=route;choose.value=id
  history.replaceState(null,'','#route'+(id+1))
  const points=active.points
  dist=[0]
  for(let i=1;i<points.length;i++){
   const p=points[i],q=points[i-1]
   dist.push(dist[i-1]+Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2]))
  }
  end=dist.at(-1);at=0;bar.max=Math.ceil(end*100)
  app.classList.add('guided');ui.hidden=false
  world.guided=true;world.resize()
  seek(0)
 }
 function step(delta){pause();seek(at+delta)}
 button.onclick=()=>begin(Math.max(0,tracks.findIndex(t=>t.frames.includes(state().idx))))
 $('#endPath').onclick=finish;play.onclick=toggle
 $('#pathNext').onclick=()=>step(.5)
 $('#pathBack').onclick=()=>step(-.5)
 bar.oninput=()=>{pause();seek(+bar.value/100)}
 choose.onchange=()=>begin(+choose.value)
 world.canvas.addEventListener('pointerdown',pause)
 world.canvas.addEventListener('wheel',e=>{if(active)step(Math.sign(-e.deltaY)*.62)},{passive:true})
 window.addEventListener('blur',pause)
 $('#help').addEventListener('click',pause)
 function key(e){
  if(e.code==='Escape')return finish()
  if(e.target===choose)return
  if(e.code==='Space'){e.preventDefault();if(!e.repeat)toggle();return}
  const d={ArrowRight:.5,ArrowLeft:-.5,KeyW:.5,KeyS:-.5,Home:-end,End:end}[e.code]
  if(d!==undefined){e.preventDefault();step(d)}
 }
 return {begin,key,clear,pause,finish,get active(){return !!active}}
}
