import {createTour} from './tour.js'
import {World,decompress} from './model.js'
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)]
const site=$('#app')
const P=JSON.parse($('#photos').textContent)
$('#photos').remove()
const icons={
 photo:'M3 6h4l2-3h6l2 3h4v14H3ZM16 13a4 4 0 1 1-8 0 4 4 0 1 1 8 0M18 9h1',
 box:'M12 2 3 7v10l9 5 9-5V7zm0 20V12m-9-5 9 5 9-5M7.7 4.5l9 5',
 walk:'M10 5a2 2 0 1 0 4 0 2 2 0 1 0-4 0 M6 13l1-3 5-2 3 4 4 1M12 8l-1 7 4 2 2 5M11 15l-3 6-3 1',
 compare:'M12 2v20M8 5H3v14h5M16 5h5v14h-5M16 10l2 2-2 2M8 10l-2 2 2 2',
 info:'M21.5 12a9.5 9.5 0 1 1-19 0 9.5 9.5 0 0 1 19 0M12 16v-5h-1.5M12 7.4v.25',
 full:'M3 9V3h6m6 0h6v6M3 15v6h6m6 0h6v-6',pin:'M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 0 1 16 0M15 10a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
 tree:'M6 17a4 4 0 0 1-.3-7.9A6 6 0 0 1 18 9a4 4 0 0 1-.3 8ZM12 9v13M8 12l4 3 4-3m-7 10h6',
 sun:'M17 12A5 5 0 1 1 7 12a5 5 0 1 1 10 0M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M19 5l-1.5 1.5m-11 11L5 19',
 plus:'M5 12h14M12 5v14',minus:'M5 12h14',reset:'M4 11a8 8 0 1 1 1.9 6.2M4 4v7h7',index:'M3 5h5v5H3zm0 9h5v5H3zM12 6h9m-9 3h6m-6 6h9m-9 3h6',
 prev:'M14.5 5 8 12l6.5 7',next:'M9 5l6.5 7L9 19',down:'M5 9l7 7 7-7',close:'M5 5l14 14M19 5 5 19',search:'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0m-2 5 6 6'
}
function svg(k){return '<svg viewBox="0 0 24 24" focusable="false" aria-hidden="true"><path d="'+icons[k]+'"/></svg>'}
for(let i of $$('i[data-i]'))i.innerHTML=svg(i.dataset.i)
const groups=[
 ['全校与俯视',[1,33,34,35,36,37,67,68]],
 ['三院连廊、露台与教室',[100,101,102,103,104,105,106,107,108]],
 ['南门、明德楼与格致楼',[5,6,2,3,72,4,66,55,46,47]],
 ['书院楼梯与平台',[81,82,83,84]],
 ['三大书院',[7,62,63,10,11,65,9,8,48,52]],
 ['图书馆与园林',[51,71,12,13,14,56,57,27,28,29,90,30,50,70,31,32,49]],
 ['体育馆入口与场内',[73,74,75,69,17,91,92,93]],
 ['博雅楼与运动区',[19,98,20,21,15,16,18,58,59,60,61]],
 ['宿舍入口与前场',[76,22,54,77,23]],
 ['寝室、内廊与楼梯',[109,110,111,112,113,114,115,116]],
 ['超市与店前小路',[78,94,79,95,80,96,89,99]],
 ['食堂与国际部',[25,97,26,53,24,64]],
 ['地面与航拍机位',[85,86,87,88,38,39,40,41,42,43,44,45]]
]
const ordinary=groups.flatMap(([g,a])=>a).filter(i=>i<=P.names.length)
const defaultIds=[1,103,100,105,109,110,73,75,22,54,78,80,81,5,2,7,12,27,16,20]
const title=n=>P.names[n-1]
const short={73:'体育馆侧门',75:'体育馆西门',22:'毓秀苑',54:'含章楼',78:'红旗连锁',80:'舞东风',81:'书院折返梯',85:'双苑前场',86:'毓秀苑门厅',87:'含章楼前场',88:'含章楼门厅',1:'全校鸟瞰',2:'明德楼',5:'盛安街南门',7:'芙蓉书院',12:'图书馆水庭',27:'曦园水榭',16:'篮球场',20:'音乐厅',38:'屋面与天井',39:'北侧楼群',40:'书院上空',41:'操场看台',42:'东侧楼群',43:'天府一街',44:'生活区',45:'东北鸟瞰'}
let tour,world,index=1,mode='orbit',tipTimer
const directions=()=>matchMedia('(pointer:coarse)').matches?'拖动转头，用下方方向键移动':'拖动转头，按 W A S D 移动'
const slow=matchMedia('(prefers-reduced-motion: reduce)').matches
function tip(text,d=2200){
 const el=$('#hint');el.textContent=text;el.classList.add('on');clearTimeout(tipTimer)
 tipTimer=setTimeout(()=>el.classList.remove('on'),d)
}
function renderList(s=''){
 let groupBox=$('#spots')
 const text=s.trim().toLowerCase()
 groupBox.replaceChildren()
 for(const [cat,ids] of groups){
  let hits=ids.filter(n=>n<=P.names.length&&(title(n)+' '+String(n).padStart(2,'0')+' '+cat).toLowerCase().includes(text))
  if(!hits.length)continue
  const heading=document.createElement('h3');heading.textContent=cat;groupBox.appendChild(heading)
  for(const n of hits){
   const btn=document.createElement('button')
   btn.dataset.n=n;btn.setAttribute('aria-current',index===n)
   const num=String(n).padStart(2,'0')
   btn.innerHTML='<code>'+num+'</code><span></span><i>'+svg('next')+'</i>'
   btn.querySelector('span').textContent=title(n)
   btn.onclick=()=>go(n);groupBox.appendChild(btn)
  }
 }
 if(!groupBox.children.length)groupBox.textContent='没有找到这个机位，试试楼名或编号。'
}
function showList(v){
 $('#list').hidden=!v;$('#openlist').setAttribute('aria-expanded',v)
 if(v){
  $('#search').value='';renderList()
  $('#spots [aria-current="true"]')?.scrollIntoView({block:'nearest'})
  if(innerWidth>760)$('#search').focus()
 }else $('#search').blur()
}
function strip(){
 const list=defaultIds.includes(index)?defaultIds:
 groups.find(([_,a])=>a.includes(index))?.[1]||defaultIds
 const key=list.join(',')
 let film=$('#film')
 if(film.dataset.key!==key){
  film.replaceChildren();film.dataset.key=key
  for(const i of list){
   const btn=document.createElement('button');btn.className='slide';btn.dataset.n=i
   btn.innerHTML='<code></code><span></span>'
   btn.querySelector('span').textContent=short[i]||title(i)
   btn.querySelector('code').textContent=String(i).padStart(2,'0')
   btn.title=title(i);btn.onclick=()=>go(i);film.appendChild(btn)
  }
 }
 for(const el of $$('#film button'))el.setAttribute('aria-current',String(+el.dataset.n===index))
 let here=film.querySelector('[aria-current="true"]')
 if(here&&film.scrollWidth>film.clientWidth){
  film.scrollTo({left:here.offsetLeft-here.offsetWidth/2-film.clientWidth/2,behavior:slow?'instant':'smooth'})
 }
}
function interfaceState(){
 site.dataset.mode=mode
 $('#walkkeys').hidden=mode!=='walk'
 for(const b of $$('.modes button'))b.setAttribute('aria-pressed',String(b.dataset.mode===mode))
 $('#frame').textContent=String(index).padStart(2,'0')
 $('#location').textContent=title(index)
 if(!tour?.active&&[78,80].includes(index))tip(index===78?'店面有实拍，具体楼段为估算。':'舞东风的具体楼段和门洞位置为估算。',3000)
 $('#tips').textContent=!world?'静态预览　启用 WebGL 2 即可自由转动':mode==='orbit'?'拖动旋转　滚轮缩放　右键平移　双击聚焦':mode==='walk'?'拖动转头　W A S D 移动　Q E 升降':'左右拖动分界线　同机位对照'
 showList(false);strip()
}
function layout(){
 if(world)return world.resize()
}
function go(n,requested){
 if(n<1||n>P.names.length)return
 tour?.clear()
 mode=requested||(mode==='walk'&&n!==33?'walk':'orbit')
 index=n
 if(site.dataset.ready&&location.hash!=='#'+n)history.replaceState(null,'','#'+n)
 interfaceState()
 if(world)world.setFrame(n,mode)
}
function switchMode(m){
 if(!world)return
 if(tour?.active){
  tour.clear();history.replaceState(null,'','#'+index);mode=m;interfaceState();world.changeMode(mode);world.resize();return
 }
 if(mode===m)return
 if(m==='walk'&&(world.camera.position.z>50||index===33)){
  go(5,'walk');return tip(directions())
 }

 mode=m;interfaceState();world?.changeMode(mode)
 if(m==='walk')tip(directions())
}
function next(delta){
 const i=ordinary.indexOf(index)
 go(ordinary[(i+delta+ordinary.length)%ordinary.length])
}
function ui(){
 $('#study').onclick=()=>{
  const url=new URL('https://github.com/WilderNoTrack/OpenQigao/issues/new')
  url.searchParams.set('template','model.yml')
  url.searchParams.set('title','[建模] '+String(index).padStart(2,'0')+' '+title(index)+' · ')
  url.searchParams.set('spot',String(index).padStart(2,'0')+' '+title(index))
  window.open(url,'_blank','noopener,noreferrer')
 }
 $('#openlist').onclick=()=>showList($('#list').hidden)
 $('#closeList').onclick=()=>showList(false)
 $('#search').oninput=e=>renderList(e.target.value)
 $('#search').onkeydown=e=>{if(e.key==='Enter')$('#spots button')?.click();if(e.key==='Escape')showList(false)}
 $('#view').addEventListener('pointerdown',()=>showList(false))
 $('#prev').onclick=()=>next(-1);$('#next').onclick=()=>next(1)
 $('#home').onclick=()=>go(1,'orbit')
 $('#compass').onclick=()=>go(33,'orbit')
 $('#reset').onclick=()=>go(index,mode)
 $('#plus').onclick=()=>world?.zoom(1);$('#minus').onclick=()=>world?.zoom(-1)
 $('#help').onclick=()=>{showList(false);$('#guide').showModal()}
 $('#closeHelp').onclick=()=>$('#guide').close()
 $('#guide').onclick=e=>{
  if(e.target!==e.currentTarget)return
  const r=e.currentTarget.getBoundingClientRect()
  if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)e.currentTarget.close()
 }
 if(!document.fullscreenEnabled)$('#full').hidden=true
 $('#full').onclick=async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await site.requestFullscreen()}catch{tip('可通过浏览器菜单进入全屏')}}
 $('#fold').onclick=()=>{$('#dock').classList.toggle('folded');layout()}
 for(const b of $$('.modes button'))b.onclick=()=>switchMode(b.dataset.mode)
 for(let [id,k,msg] of [['trees','trees','树木与藤蔓'],['shadow','shadows','日照阴影'],['labelsBtn','tags','地名标注']]){
  const b=$('#'+id);b.onclick=()=>{
   if(!world)return
   if(k==='tags'&&!world.tags&&world.camera.position.z<28)go(33,'orbit')
   world.toggle(k)
   b.setAttribute('aria-pressed',world[k])
   tip((world[k]?'已显示':'已隐藏')+msg,1300)
  }
 }
 for(let b of $$('#walkkeys button')){
  b.onpointerdown=e=>{e.preventDefault();b.setPointerCapture(e.pointerId);world.keys.add(b.dataset.key);world.queue()}
  b.onpointercancel=b.onlostpointercapture=b.onpointerup=()=>world?.keys.delete(b.dataset.key)
 }
 window.addEventListener('resize',layout)
 window.addEventListener('keydown',e=>{
  if($('#guide').open||e.metaKey||e.ctrlKey||e.altKey)return
  if(tour?.active)return tour.key(e)
  if(e.target===$('#search'))return
  if(e.code==='Escape'){
   if(!$('#list').hidden)return showList(false)
   if(site.classList.contains('minimal')){site.classList.remove('minimal');layout();return}
   if(mode!=='orbit')return switchMode('orbit')
  }
  if(e.code==='KeyH'){
   showList(false)
   site.classList.toggle('minimal');layout()
   if(site.classList.contains('minimal'))tip('按 H 恢复工具栏')
  }
  if(e.code==='KeyR')go(index,mode)
  if(e.code==='KeyT')$('#trees').click()
  if(e.code==='ArrowRight'||e.code==='ArrowLeft'){e.preventDefault();next(e.code==='ArrowRight'?1:-1)}
  if(mode==='walk'&&['KeyW','KeyA','KeyS','KeyD','KeyE','KeyQ','ShiftLeft','ShiftRight'].includes(e.code)){
   e.preventDefault();world.keys.add(e.code);world.queue()
  }
 })
 window.addEventListener('keyup',e=>world?.keys.delete(e.code))
}
function load(text,n){$('#status').textContent=text;$('#progress').value=n;return new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}
async function start(){
 try{
  await load('正在载入建筑与景观',18)
  const gl=document.createElement('canvas').getContext('webgl2',{antialias:true,powerPreference:'high-performance',alpha:false,preserveDrawingBuffer:false})
  if(!gl)throw new Error('WebGL 2 unavailable')
  const scene=await decompress()
  await load('正在布置校园与机位',58)
  world=new World(scene,go,tip,gl)
  await load('正在计算日照与树影',83)
  go(1,'orbit')
 }catch(err){
  if(err.message!=='WebGL 2 unavailable')console.warn('3D mode failed',err)
  $('#status').textContent='三维校园加载失败，请使用支持 WebGL 2 的浏览器并启用硬件加速。'
  $('#progress').hidden=true
  return
 }
 ui()
 tour=createTour(world,P.routes,go,()=>({idx:index,mode}))
 function jump(){
  const k=location.hash.slice(1)
  if(/^route\d+$/.test(k)){
   const i=Number(k.slice(5))-1
   if(!P.routes?.[i])return
   if(tour)return tour.begin(i)
   go(P.routes[i].frames[0]);return tip('沿路查看需要 WebGL 2，已切换到该路线的渲染图。',4000)
  }
  if(/^\d+$/.test(k)&&+k>0&&+k<=P.names.length)go(+k,'orbit')
 }
 window.addEventListener('hashchange',jump);jump()
 await load('校园已就绪',100)
 $('#loading').style.opacity=0
 $('#loading').style.pointerEvents='none'
 setTimeout(()=>$('#loading').remove(),380)
 site.dataset.ready=world?'3d':'images'
}
start()
