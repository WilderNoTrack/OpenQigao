"""生活区。两个门楼共同使用从 V11 反推的地面坐标系，门厅均留出中间通道。"""
from openings import *
from flora import tree,bush,hedge,leafpack,cycad
from random import Random
rd=Random(223928)
S=1.094
def ex(x):return -212.5+x*S
def ny(y):return 119.74+y*S
def zz(z):return 1.09+z*S
GY=ny(20.10)
GX=ex(38.14)
YY=ex(9.34)
HZ=ny(10.39)
GF=.093
TOP=zz(-.342)
P=zz(2.251)
TOPCAP=zz(3.64)
FL=3.596
EAV=23.16
WATER=4.728
XWEST=-250.50
XEAST=-125.21
REDFACE=148.72
WUFACE=130.86
SHOPW=22.46
material('dormred','A24738',.82,0,'brick')
material('dormmat','C4C0B7',.58,0,'stucco')
material('dormst','DBD6CB',.41,.09,'stone')
material('dormdark','504A43',.46,.26)
material('dormac','515551',.42,.26)
material('acblade','90948D',.4,.42)
material('dormlouver','414843',.56,.31)
material('dormsign','69212A',.44,.13,'wood')
material('dormplaza','746860',.83,0,'paver')
material('dormpath','ADA69C',.67,0,'paver')
material('dormbench','874633',.44,0,'wood')
material('dormboard','3B5B42',.43,.11)
material('dormled','E91D3E',.33,.06)
material('billboard','ACC6D6',.31,.16)
material('softgold','F6E3AD',.41,.22)
def roomcell(x,z,w,ground=False,inner=False):
 # Louvred compressor boxes and paired top-hinged bathroom windows.
 with at(x,0,z):
  ww=w*.339
  for sign in [-1,1]:
   u=w*.221*sign
   p=rd.choice(['glass1','glass','glass2','glass2','glass1','glass'])
   box('dormdark',u,-.038,.704,ww+.031,.136,.936)
   box('dormdark',u,-.038,3.197,ww+.031,.136,.092)
   for edge in [-1,1]:box('dormdark',u+edge*(ww-.047)*.5,-.038,2.158,.085,.135,1.996)
   window(u,-.121,1.173,ww-.122,1.979,3,'sash','roompane',.256,sill=False,deep=.026,th=.043)
   if rd.random()<.41:
    s=rd.choice([-1,1]);tint=rd.choice(['drape','drape2','glass3','pebble'])
    box(tint,u+s*(ww-.26)*.5,.107,1.906,.157,.043,1.347)
   box('stepDark',u,-.067,1.161,ww+.029,.332,.066)
   box('dormlouver',u,-.125,.716,ww-.034,.075,.839)
   for iz in range(7):
    box('acblade',u,-.169,.351+iz*.116,ww-.046,.047,.039)
   box('acblade',u,-.179,.713,.049,.063,.824)
   u=w*.451*sign
   box('dormdark',u,-.037,2.072,w*.066+.021,.086,2.184)
   window(u,-.09,1.034,w*.059,2.064,1,'ironLight',rd.choice(['glass2','glass1','glass2']),transom=.72,sill=False,deep=.022,th=.042)
   if rd.random()<.35 and not ground:
    beam('pale',(u,-.114,1.571),(u,-.312,1.084),w*.058,.023)
    for side in [-1,1]:beam('silver',(u+side*w*.028,-.12,1.551),(u+side*w*.028,-.306,1.057),.033)
  if not ground:
   box('ivory',0,-.061,1.769,w*.102,.167,3.02)
   if not inner:
    for s in [-1,1]:
     with at(.373*w*s,-.036,3.303):
      rod('grano2',(0,.054,0),(0,-.052,0),.059,n=8)
      rod('shade',(0,-.048,0),(0,-.064,0),.032,n=7)
def perforated(a,b,N,lo,hi,ground):
 # Main window holes follow the same local coordinate system as the original louvers.
 form=rect(a,lo,b,hi)
 w=(b-a)/N
 for u in centers(a,b,N):
  for s in [-1,1]:
   x=u+s*w*.221;w2=(w*.339-.122)*.5
   for i in (range(1) if ground else range(1,6)):
    z=.615 if not i else WATER+(i-1)*FL
    form=form.difference(rect(x-w2,z+1.173,x+w2,z+3.152))
 # Leave the path from the Hanzhang entrance to the main dormitory hall open.
 if ground and -181<coord(b)[0]<-180 and abs(coord()[1]-120.322)<.016:
  p=coord()[0]
  form=form.difference(rect(p+165.21,.665,p+169.896,4.117))
 if ground:
  for t in points(a,b,round((b-a)/1.163)+1)[1:-1]:
   profile('dormline',form.intersection(rect(t-.006,lo,t+.006,hi)),-.005,.006)
  for h in points(lo,hi,7)[1:-1]:
   profile('dormline',form.intersection(rect(a,h-.007,b,h+.007)),-.006,.006)
 profile('dormmat' if ground else 'dormred',form,0,.271)
def elevation(x,y,w,deg=0,lower=True,upper=True,step=7.753,inward=False):
 if w<.25:return
 with at(x,y,0,deg):
  N=max(1,round(w/step))
  if upper:
   perforated(-w/2,w/2,N,WATER,EAV-.054,False)
   box('coping',0,.011,EAV-.383,w,.31,.216)
   box('cc2',0,.015,EAV-.205,w,.51,.099)
   box('ivory',0,-.121,EAV-.069,w+.061,.93,.122)
  if lower:
   # Pass the world-space entrance span explicitly; a mesh buffer has its own local transform.
   perforated(-w/2,w/2,N,.01,WATER,True)
   box('stepDark',0,-.024,.152,w,.233,.282)
   box('grano2',0,-.093,WATER-.099,w,.422,.158)
  for col,u in enumerate(centers(-w/2,w/2,N)):
   for i in range(6):
    if (i==0 and not lower) or (i>0 and not upper):continue
    if not i and abs(y-120.322)<.01 and -170.7<x-u<-164:continue
    roomcell(u,.615 if not i else WATER+(i-1)*FL,w/N,not i,inward)
  if upper:
   for u in (-w*.5+.189,w*.5-.189):
    cyl('dormline',u,-.205,WATER,.056,EAV-WATER-.198,8)
    for j in range(5):box('acblade',u,-.165,WATER+j*FL+.657,.194,.142,.064)
def endwall(x,y,dep,deg,glazed=False,ground=True):
 with at(x,y,0,deg):
  base('dormred',0,.239,WATER,dep,.478,EAV-WATER-.211)
  if ground:gridwall('dormmat',0,0,.047,dep,WATER-.052,round(dep/1.172),6,.456,'dormline')
  box('grano2',0,-.038,WATER-.101,dep+.02,.442,.183)
  if ground:box('stepDark',0,-.021,.196,dep,.116,.349)
  for i in range(0 if ground else 1,6):
   z=.573 if not i else WATER+(i-1)*FL
   if glazed:
    curtain(0,-.052,z+.058,5.538,3.424,5,2,'ironLight','glass3',th=.069)
    box('cc',0,-.267,z+.061,5.702,.724,.177)
   else:
    box('stepDark',0,-.053,z+1.57,2.19,.169,3.262)
    window(0,-.182,z+.875,1.78,2.012,2,'frame','glass1',transom=.35,th=.07)
    box('ivory',0,-.177,z+.353,2.021,.175,.586)
  for s in (-1,1):
   cyl('dormac',s*1.193,-.154,WATER,.073,EAV-WATER-.183,9)
   if ground:box('porchfloor',s*1.193,-.093,2.24,.302,.196,4.462)
  box('cc',0,0,EAV-.136,dep,.692,.254)
def roofs():
 for name,x,y,w,d,rot in [
  ('含章楼南翼',-152.85,111.28,56.56,19.7,0),('含章楼北翼',-159.5,150.6,70.04,19.75,0),
  ('含章楼东翼',-131.65,131.28,54.76,14.72,90),('毓秀苑南翼',-230.87,129.13,41.38,19.77,0),
  ('毓秀苑北翼',-222.54,168.55,56.43,19.81,0),('毓秀苑西翼',-243.99,148.3,54.18,14.62,90)]:
  with mesh(name+'｜屋面、老虎窗与通气口',x,y,0,rot):
   box('grano2',0,0,EAV-.203,w-.853,d-.861,.343)
   hip(0,0,w,d,EAV,2.81 if d>17 else 2.199,'tile2')
   if not rot:
    for u in (-w*.273,w*.297):
     for sx in [-.693,.693]:venttower(u+sx,.04,EAV+1.614)
   if '南翼' in name:
    box('cc2',0,-.401,EAV+2.386,10.4,4.184,.334)
    roofkit(.12,0,EAV+2.549,3)
 with mesh('两苑衔接部｜平台、女儿墙和排水口',-202.17,150.664):
  box('grano',0,0,EAV-.18,17.213,18.824,.402)
  box('stepDark',0,0,EAV+.004,17.165,18.797,.065)
  for dx in (-8.39,8.39):box('ivory',dx,0,EAV+.27,.231,18.646,.496)
  for dy in (-9.22,9.22):box('ivory',0,dy,EAV+.27,16.953,.231,.496)
  roofkit(0,0,EAV+.037,2)
def dormskin():
 roofs()
 # The walls end where the perpendicular wings begin. Shopfronts and entrances occupy the omitted lower bays.
 with mesh('含章楼｜南北翼、窗下百叶和双高气窗'):
  elevation((-180.82+XEAST)/2,102.329,XEAST+180.82)
  elevation((-180.82-138.09)/2,120.322,42.73,180,inward=True)
  endwall(-180.82,111.326,17.999,-90)
  elevation((-194.027+XEAST)/2,159.613,XEAST+194.027,180)
  elevation((-210.516-138.09)/2,GY,72.426,0,False,True,inward=True)
  elevation((GX-138.09)/2,GY,-138.09-GX,0,True,False,inward=True)
  wall('dormred',-194.12,GY,WATER,-193.66,159.921,EAV-.211)
  wall('dormred',-179.02,120.323,WATER,-177.09,120.995,EAV-.469)
  # The interior plan supplies all slabs and real openings in the staircase core.
 with mesh('毓秀苑｜南北翼及东山墙'):
  elevation((XWEST-210.516)/2,120.123,-210.516-XWEST)
  elevation((-237.559-210.516)/2,138.108,27.043,180,inward=True)
  endwall(-210.516,129.121,17.999,90)
  elevation((XWEST-195.121)/2,177.551,-195.121-XWEST,180)
  elevation((-237.559-210.516)/2,159.542,27.043,0,inward=True)
  endwall(-195.121,168.543,18.018,90)
  wall('dormred',-210.516,GY,WATER,-209.941,159.703,EAV-.278)
  endwall(-210.536,(GY+159.542)*.5,159.542-GY,-90,True,False)

 for name,x,xc,a,b,yc,ang in [('毓秀苑西翼',XWEST,-237.559,120.123,177.551,REDFACE,-90),('含章楼东翼',XEAST,-138.09,102.329,159.613,WUFACE,90)]:
  with mesh(name+'｜侧立面及内庭'):
   lo,hi=(138.108,159.542) if ang<0 else (120.322,GY)
   elevation(x,(a+b)/2,b-a,ang,False)
   elevation(xc,(lo+hi)/2,hi-lo,-ang,True,True,inward=True)
   for fr,to in [(a,yc-SHOPW/2),(yc+SHOPW/2,b)]:
    elevation(x,(fr+to)/2,to-fr,ang,True,False)

 with mesh('双苑｜内庭小径和植栽'):
  for x0,x1,y0,y1 in [(-237.56,-210.52,138.108,159.542),(GX,-138.085,120.322,GY)]:
   slab('dormplaza',x0,y0,x1,y1,.106)
   with at((x0+x1)*.5,(y0+y1)*.5):
    for s in [-1,1]:
     box('grano2',0,s*8.025,.109,x1-x0,.472,.062)
     box('dormbench',.362,s*6.618,.489,5.614,.721,.118)
     for xx in (-2.042,0,2.767):base('grano3',xx,s*6.618,.119,.251,.671,.342)
     box('lawn2',1.63,s*3.906,.121,15.18,4.39,.191)
     for v in (-2.017,2.017):hedge(-5.805,s*3.906+v,9.11,s*3.906+v,.657,.611,'hedge',.145)
     for xx in [-4.155,2.438,7.233]:
      px,py,pz=coord(xx,s*3.954,.172)
      tree(px,py,9.04+rd.uniform(.2,2.94),3.467,'香樟',pz)
      bush(px+.974,py+.262,.991,1.113,'黄杨',pz)

def sky(x,y,z,w,d,rise):
 # Low square-pyramid skylight.
 with at(x,y,z):
  base('cc3',0,0,0,w+.2,d+.2,.223)
  corners=[(-w/2,-d/2,.196),(w/2,-d/2,.196),(w/2,d/2,.196),(-w/2,d/2,.196)]
  for i in range(4):
   p,q=corners[i],corners[(i+1)%4];apex=(0,0,rise+.193)
   tri('skylight',p,q,apex)
   for t in (0,.25,.5,.75):beam('silver',mix3(p,q,t),apex,.054 if t else .1)
   beam('coping',mix3(p,apex,.45),mix3(q,apex,.45),.037)
  sphere('silver',0,0,rise+.211,.12,n=10)
def shrubpot(x,y,z,h=1.36):
 with at(x,y,z):
  cyl('dormst',0,0,0,.146,.282,16,.213)
  cyl('grano2',0,0,.264,.228,.066,16,.223)
  cyl('dirt',0,0,.335,.202,.009,16)
  for i in range(8):
   q=i*2.4
   beam('bark',(0,0,.293),(.158*cos(q),.145*sin(q),h-.117),.021)
  for i in range(5):
   sphere('hedge',.061*cos(i*2.4),.061*sin(i*2.4),.418+.242*i*h/1.364,.228,.222,.239,n=7,l=4,jitter=.18)
  leafpack((0,0,.99*h/1.36),(.347,.354,.494*h),2,265,662,.081)
  leafpack((0,0,h+.021),(.409,.358,.178),3,891,235,.089)
def board(x,y,z,w=1.241):
 with at(x,y,z):
  box('sash',0,0,.0,w,.092,.793)
  box('billboard',0,-.051,0,w-.078,.019,.704)
  box('schoolblue',0,-.065,.264,w-.078,.01,.048)
  for i in range(3):
   box('paper',(i-1)*.321,-.068,-.082,.272,.01,.324)
   for j in range(6):box('schoolblue',(i-1)*.321,-.076,-.029-j*.03,.198,.014,.009)
def signbar(x,y,z,w,txt):
 with at(x,y,z):
  box('dormsign',0,-.074,0,w,.168,.633)
  for i in [-1,1]:box('mahogany',0,-.091,i*.298,w+.013,.172,.027)
  text3(txt,0,-.159,0,.423,'softgold','书',1.097,.032)
def dormdoor(hz):
 name='含章楼' if hz else '毓秀苑'
 x,y,ang=(GX,HZ,-90) if hz else (YY,GY,0)
 width=(5.358 if hz else 5.874)*S
 gap=(2.693 if hz else 3.042)*S
 portal=width/2
 left,right=(-10.642,10.86) if hz else (-8.233,4.18)
 with mesh(name+'｜首层门楣、石材分缝、玻璃双门',x,y,0,ang):
  # Opaque portions frame the opening. The doorway has no hidden back plate.
  if hz:
   walls=[(left,-10.09),(-3.761,-portal),(portal,3.789),(10.213,right)]
   wings=[(-10.09,-3.761),(3.789,10.213)]
  else:
   walls=[(left,-6.946),(-4.199,-portal),(portal,right)]
   wings=[(-6.946,-4.199)]
  for a,b in walls:gridwall('dormst',(a+b)/2,-.04,.039,b-a,P-.039,1,5,.514,'dormline')
  for a,b in wings:
   u=(a+b)*.5
   if hz:
    glass_bay(u,.041,TOP,b-a,P-TOP,5,'sash','milky',2)
    base('stepDark',u,.143,.064,b-a,.346,TOP-.06)
   else:
    glassblocks(u,.061,TOP+.061,b-a,P-TOP-.062)
    box('grano3',u,.192,TOP/2+.03,b-a,.4,TOP+.061)
    box('grano',u,-.027,TOP+.04,b-a,.492,.083)
  c=(left+right)*.5;w=right-left
  gridwall('dormst',c,-.042,P,w,TOPCAP-P,max(1,round(w/2.63)),2,.934,'dormline')
  box('dormdark',c,-.073,zz(3.018),w,.166,.073)
  box('grano2',c,-.169,TOPCAP-.096,w+.14,.648,.174)
  box('stepDark',c,-.156,TOPCAP+.024,w+.206,.731,.082)
  box('ivory',c,.481,P-.022,w,.908,.09)
  # Irregular side lights with a flush central opening.
  glass_port(0,.102,TOP,width,P-TOP,gap,2.236,None,91,2,'milky','sash',False)
  for s in (-1,1):
   u=s*(gap+width)/4
   box('sash',u,.054,TOP+1.037,(width-gap)*.5,.11,.071)
   box('sash',u,.054,TOP+2.154,(width-gap)*.5,.11,.062)
   box('dormdark',s*portal,.032,TOP+(P-TOP)/2,.08,.188,P-TOP)
  signbar(0,-.137,zz(2.667 if hz else 2.681),1.672 if hz else 1.735,name)
  if hz:badge(3.345,-.071,2.831,'含章楼',.429)
  else:badge(-7.508,-.067,2.941,'毓秀苑',.519)
  board((gap+width)/4,.019,TOP+1.694,1.184 if hz else 1.339)
  for u in [-2.512,-1.32,1.32,2.541]:
   cyl('striplight',u,.158,P-.092,.054,.056,9)
  for z in [2.971,3.241]:box('sash',0,.458,z,.081,.156,.078)
  # Small side office, entrance desk, and a green noticeboard with a glass-block lower panel.
  depth=7.413 if hz else 8.078
  board_y=5.176 if hz else 6.48
  lineslab(c,depth/2,TOP,w,depth,.91,.91,'hallfloor',th=TOP-.038)
  box('ivory',c,depth/2+.398,P+.37,w,depth-.42,.483)
  box('cc2',c,depth/2+.445,TOPCAP-.208,w,depth-.491,.428)
  box('dormdark',0,board_y,TOP+1.721,4.537,.172,1.356)
  box('dormboard',0,board_y-.094,TOP+1.721,4.425,.036,1.23)
  for v in range(4):
   box('hedge2',0,board_y-.126,TOP+1.896-.184*v,3.901,.014,.009)
  text3('含章楼' if hz else '毓秀苑',0,board_y-.116,TOP+2.138,.145,'softgold','楷',1.2,.021)
  if hz:
   glassblocks(0,board_y,TOP+.021,4.412,1.056)
   box('stepDark',0,board_y,TOP+.036,4.624,.296,.069)
  else:
   for u in (-2.219,2.219):box('ironLight',u,board_y,TOP+1.263,.119,.132,2.539)
  if not hz:
   with at(-1.64,2.463,TOP):
    box('beech',-.345,.36,.372,1.973,.739,.751)
    box('oak',-.352,.363,.769,2.066,.791,.06)
    box('sash',-.572,.419,1.079,.474,.084,.311)
    box('ironLight',-.572,.437,.881,.047,.109,.163)
    box('coping',-.572,.407,.819,.181,.134,.028)
   for i in range(36):box('wood',-4.094,.497+i*.162,TOP+1.544,.143,.083,3.082)
  for t in (1.388,3.563,5.746):
   for xx in [-1.63,1.63]:
    box('striplight',xx,t,P+.088,.952,.242,.059)
    area_light(xx,t,P-.063,58,1.883,(.965,.957,.924),label=name+'廊灯')
  area_light(0,-2.621,4.19,245,5.452,(.93,.98,1),(0,1,-.75),'入口反射')
  if hz:
   sky(0,3.912,TOPCAP,4.291,4.147,1.258)
   for ux in (-7.011,6.796):
    area_light(ux,4.117,3.151,872,4.453,(.908,.992,1),(0,.8,-.876),'侧廊天光')
    area_light(ux,5.611,2.855,144,3.981,(.89,.969,1),(0,-1,-.263),'玻璃廊反射')
   area_light(0,8.214,3.633,869,5.533,(1,.999,.971),(0,-1,-.433),'内院反射')
   for u in (-8.98,-5.926,-3.351,3.351,5.926,8.98):
    box('paper',u,4.897,P+.003,.17,5.302,.223)
   for u in [-7.694,7.694]:sky(u,3.471,TOPCAP,2.89,3.851,.911)
   # Rear step overlooks the landscaped court, which is set slightly lower.
   with at(0,depth+1.541,GF,180):stone_steps(0,0,0,13.396,1.543,TOP-GF,4)
   for v in (-7.406,7.406):
    box('dormst',v,depth-.206,TOP+1.492,.586,.609,3.216)
    box('dormst',v,depth-.206,TOP+3.132,5.418,.633,.276)
   for u in [-6.22,-5.469,5.69]:
    cycad(u,.963,TOP,.632,int(482+u*54))
  else:
   # Return is open to the west court, behind the right-angled glass brick screen.
   for yy in (1.614,5.28,7.917):box('dormst',-7.982,yy,TOP+1.501,.519,.524,3.062)
   with at(-9.703,4.511,GF,-90):stone_steps(0,0,0,6.319,1.479,TOP-GF,4)
   gridwall('dormst',-7.528,10.814,TOP,1.054,3.411,1,4,.25,'pale')
   gridwall('dormst',.746,10.814,TOP,9.835,3.411,7,4,.25,'pale')
   box('dormst',-5.575,10.95,3.797,2.862,.271,.632)
   hedge(-4.041,9.295,4.007,9.295,.719,1.432,'hedge2',TOP)
   for u in [-3.797,-2.292,.006,2.359]:
    shrubpot(u,9.692,TOP,1.517)
   area_light(0,7.209,3.761,302,4.846,(1,.989,.966),(0,.91,-1),'毓秀苑天井')
   area_light(-1.328,6.653,3.062,79,4.073,(1,.998,.963),(.038,-1,-.28),'穿堂光')
   box('grano2',-2.,13.052,TOP/2,12.517,10.018,TOP)
   for sx in (-1,1):box('dormred',4.693+sx*.643,4.528,2.306,1.79,9.102,4.567)
   box('grano2',-1.079,11.138,WATER-.311,14.331,13.469,.301)
   box('dormmat',5.289,4.886,2.084,1.6,9.484,4.02)
   sky(-6.045,1.669,TOPCAP,3.976,3.484,1.792)
 with mesh(name+'｜门前踏步、坡道与盆栽',x,y,0,ang):
  a,b=(-4.229,4.114) if hz else (-7.912,4.039)
  back=1.208 if hz else 1.316
  lineslab((a+b)*.5,-back*.5,TOP,b-a,back,1.132,.713,'porchfloor',th=TOP-.042)
  m,n=(-4.193,4.179) if hz else (-4.47,4.558)
  stone_steps((m+n)*.5,-back-1.411,GF,n-m,1.414,TOP-GF,4,'step')
  for s in [-1,1]:
   if hz and s<0:continue
   shrubpot(3.762*s if hz else (3.618 if s>0 else -4.017),-.897 if s>0 else -1.313,TOP,1.254 if s>0 else 1.653)
  if hz:
   profile('porchfloor',[(4.094,.059),(8.909,.059),(8.909,GF),(4.094,TOP)],-1.704,1.642)
   for sy in (-1.638,-.186):
    rail((4.169,sy,TOP),(8.861,sy,GF),.837,1.37,'silver',.046,1,True,.061)
   with at(9.639,-2.093):
    stone_steps(0,-.931,GF,2.066,1.321,TOP-GF,4,'step')
    for sx in [-1.039,1.039]:
     rail((sx,-.93,GF+.144),(sx,.398,TOP),.872,.86,'silver',.048,0,True)
   base('porchfloor',9.806,-.917,GF,1.801,1.84,TOP-GF)
   shrubpot(-3.802,-1.549,GF,1.142)
   cycad(-5.599,-1.883,GF,.946,6234)
  else:
   rail((-7.917,-1.217,TOP),(-4.547,-1.217,TOP),.817,1.281,'ironLight',.041,0,True,.045)
def connectingwall():
 # Yuxiu's east-gable screen leads into the wing at right angles.
 with mesh('毓秀苑｜侧墙玻璃砖与通长遮檐',-210.418,ny(14.658),0,90):
  w=11.937
  base('stepDark',0,.064,GF,w,.376,.716)
  glassblocks(0,.019,.807,w,2.729)
  for u in (-w/2,w/2):
   gridwall('dormst',u,-.116,GF,.521,3.572,1,5,.589,'dormline')
  gridwall('dormst',0,-.064,3.506,w+.43,1.479,5,2,.648,'dormline')
  box('dormdark',0,-.168,zz(3.025),w+.447,.166,.069)
  box('grano2',0,-.163,TOPCAP-.107,w+.84,.62,.221)
  box('stepDark',0,-.152,TOPCAP+.024,w+.95,.718,.087)
  lineslab(0,-.744,TOP,w-.618,1.447,1.01,.731,'dormst',th=TOP-.021)
  rail((-w/2+.441,-1.442,TOP),(w/2-1.31,-1.442,TOP),.824,1.687,'ironLight',.041,0,True,.045)
 with mesh('双苑｜北侧公告栏及首层宽窄窗',0,GY):
  a=YY+4.178;b=GX+.032
  gridwall('dormmat',(a+b)*.5,0,.046,b-a,WATER-.046,19,6,.471,'dormline')
  box('grano2',(a+b)/2,-.037,WATER-.076,b-a,.341,.138)
  for j in range(3):
   c=a+6.12+j*7.589
   roomcell(c,.643,7.506,True,True)
  u=ex(14.306)
  box('grano2',u,-.073,2.187,2.532,.188,3.874)
  box('dormdark',u,-.174,2.188,2.069,.071,3.438)
  for z,word,size in [(3.458,'成都七中',.198),(3.173,'（高新校区）',.182),(2.735,'欢迎您',.286)]:
   text3(word,u,-.217,z,size,'dormled','黑',1.391,.013)
  box('doorline',u,-.214,.605,.119,.036,.094)
  hedge(a+.222,-.443,b-1.038,-.443,.372,.632,'hedge2',.117)
  for i in range(12):bush(a+.613+i*1.931,GY-.694,.361,.418,'深绿',GF)
  box('grano2',u,-.053,4.397,2.487,.168,.654)
  box('grano',u,-.115,4.691,2.554,.297,.127)

for i,hexcol in enumerate(['83756B','82786F','776D66','837269','736862','766A60','877A70','78716C','736B66']):
 material('paving'+str(i),hexcol,.74,0,'cement')
def brickmat(a,b,c,d):
 # Horizontal and vertical pairs of two-by-one bricks make a single herringbone surface.
 h=.158
 slab('dormdark',a,b,c,d,GF-.004)
 nx=int(ceil((c-a)/h));ny0=int(ceil((d-b)/h))
 for i in range(-1,nx):
  for j in range(-1,ny0):
   t=(i+j)%4
   if t%2:continue
   xx=a+i*h;yy=b+j*h
   left=max(a,xx+.003);right=min(c,xx+(1 if t else 2)*h-.003)
   low=max(b,yy+.003);high=min(d,yy+(2 if t else 1)*h-.003)
   if left>=right or low>=high:continue
   slab('paving'+str(rd.randrange(9)),left,low,right,high,GF)
def island(x,y,r,index):
 with at(x,y,GF):
  cyl('red2',0,0,0,r-.065,.452,48)
  cyl('deep',0,0,.419,r-.009,.062,48)
  cyl('dormdark',0,0,.47,r,.039,48)
  cyl('pebble',0,0,.491,r-.31,.013,40)
  for i in range(64):
   a=tau*i/64;b=tau*(i+.928)/64
   def p(u,v,h):return (v*cos(u),v*sin(u),h)
   wood=rd.choice(['wood','dormbench','dormbench','walnut'])
   ps=[p(a,r-.449,.55),p(a,r+.036,.55),p(b,r+.036,.55),p(b,r-.449,.55)]
   quad(wood,*ps)
   for t in [0,1,2]:
    u=ps[t];v=ps[t+1];quad(wood,off(u,(0,0,-.052)),off(v,(0,0,-.052)),v,u)
   if i%2==0:
    a1=(a+b)/2
    cyl('chrom',(r-.071)*cos(a1),(r-.071)*sin(a1),.551,.011,.006,5)
  # individual pale cobbles above the fill
  for i in range(242):
   rr=sqrt((i+2)/245)*(r-.492);ang=i*2.399963+rd.uniform(-.042,.042)
   sphere(rd.choice(['cc','pebble','pale','ivory','grano2']),rr*cos(ang),rr*sin(ang),.503,.109,.085,.047,n=5,l=3,jitter=.136,rnd=rd)
  cyl('ivory',0,0,.512,.326,1.061,13,.269)
  cyl('bark',0,0,1.57,.268,1.13,11,.197)
  for j in range(4):
   a=j*2.382+.428*index
   q=(.791*cos(a),.791*sin(a),2.614+j*.253)
   rod('bark',(.013,.023,1.758+j*.128),q,.169,.123,n=8)
   rod('bark',q,(1.554*cos(a*1.038),1.554*sin(a*1.038),4.498),.133,.065,n=7)
  tree(x,y,rd.uniform(8.101,10.84),rd.uniform(3.887,4.896),'香樟',GF+.357,hero=True)
def plaza():
 with mesh('双苑前场｜人字铺地、浅色网格与排水缝'):
  brickmat(-210.515,120.257,GX,GY)
  brickmat(-210.515,103.278,-180.872,120.257)
  slab('dormplaza',-210.515,88.831,-180.871,103.278,GF-.002)
  box('grano3',-195.688,88.911,.062,29.644,.158,.101)
  for u in [ex(i) for i in (4.872,11.467,18.004,24.535,31.083,37.614)]:
   a=103.284 if u<-181.824 else 120.257
   box('grano2',u,(a+GY)*.5,GF+.001,.411,GY-a,.005)
   for h in points(a,GY,34)[1:-1]:box('dormline',u,h,GF+.004,.412,.009,.002)
  for u in [ny(i) for i in (-9.851,-3.306,3.232,9.769,16.311)]:
   a,b=-210.515,GX if u>120.217 else -180.883
   box('grano2',(a+b)*.5,u,GF+.003,b-a,.396,.004)
   for h in points(a,b,37)[1:-1]:box('dormline',h,u,GF+.006,.011,.389,.002)
  for x in [-209.932,-181.283]:
   box('shade',x,112.371,GF+.005,.239,15.491,.019)
   for i in range(214):box('ironLight',x,104.67+i*.072,GF+.018,.248,.045,.017)
  # The islands are offset, leaving sight lines between their trunks.
 with mesh('双苑前场｜红砖树池、放射木坐凳和白卵石'):
  for i,(a,b,r) in enumerate([(3.62,15.05,1.793),(16.91,12.78,2.017),(21.63,15.57,1.821),(26.88,13.86,1.839),(32.12,15.50,1.911),(26.83,5.704,1.886),(23.34,-.817,1.761),(15.4,-3.42,1.959)]):
   island(ex(a),ny(b),r,i)
  for xx,yy in [(-241.93,111),(-142.16,97),(-167.33,95.5),(-185.36,96.12),(-198.4,92.6),(-189.61,104.76),(-202.36,98.67)]:tree(xx,yy,10.5,3.66,'香樟',.099)
  for u in range(6):
   bush(-209.133+rd.uniform(-.54,.65),119.973+u*1.404,.785,.942,'深绿',GF)
  for u in [-208.781,-209.526]:
   bush(u,125.786,1.136,1.512,'黄杨',GF)
  for x,y in [(-191.321,131.164),(-187.323,124.213),(-180.738,134.937),(-198.836,136.341)]:
   area_light(x,y,5.734,654,6.309,(.936,.981,1),(.0,.09,-1),'树池间天光')
  area_light(-202.072,134.31,5.181,698,8.873,(.944,.978,1),(.01,.689,-.758),'毓秀苑树荫')
  area_light(-177.35,130.775,5.411,687,9.044,(.927,.976,1),(.621,0,-.673),'含章楼树荫')
def grounds():
 cam('22 毓秀苑',(YY+.156,GY-11.671,1.695),(YY-.237,GY,2.773),25.4)
 cam('54 含章楼',(GX-12.716,HZ-.476,1.692),(GX,HZ,2.849),24.6)
 cam('76 双苑前场',(-208.809,114.258,5.367),(-190.343,138.482,3.017),18.79)
 cam('77 从含章楼望曦园',(GX-.527,HZ-.374,2.359),(-210.45,121.015,1.871),23.34)
def residences():
 group('11 生活区·学生宿舍')
 dormskin();dormdoor(False);dormdoor(True);connectingwall();plaza();grounds()
