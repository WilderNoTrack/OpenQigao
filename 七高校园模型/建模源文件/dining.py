"""知辛堂东门立面及中庭。最新门牌位置按 2026 年实拍，首层只在中跨留门。"""
from openings import *
from random import Random
rd=Random(73)
material('mealwood','AA6743',.6,.06,'wood')
material('mealstone','A9A7A0',.27,.05,'cement')
material('mealtrim','754635',.36,.17)
BASE=1.21
CX=-309.04
CY=94.24
def easternface():
 # In the local frame one looks west from the walkway, the upper flight is on the right.
 with at(28.92,0,0,90):
  sections=[(-25.81,-20.474),(-17.578,-12.875),(-12.875,-11.614),(-4.361,-3.047),(4.423,5.792),(13.194,14.543),(21.094,25.813)]
  for a,b in sections:
   box('red',(a+b)*.5,.231,6.11,b-a,.739,9.991)
  for a in [-12.245,-3.69,5.067,13.918]:
   box('deep',a,-.166,3.377,.152,.084,4.703)
   box('red2',a,-.139,8.496,.182,.084,3.361)
  # Terminate the spandrel on either side of the upstairs landing.
  for a,b in [(-25.86,16.09),(18.742,25.86)]:
   box('red',(a+b)*.5,.181,5.869,b-a,.776,1.164)
  box('red',17.416,.181,5.587,2.652,.776,.601)
  box('step',17.416,.181,5.973,2.652,.776,.174)
  box('red',0,.196,10.704,51.72,.796,1.776)
  box('red2',-15.417,-.088,7.96,4.052,.216,6.913)
  text3('知辛堂',-15.751,-.21,8.061,.878,'gold2','书',1.445,.081,vertical=True)
  for x in [-23.838,23.893]:
   for j in range(2):window(x,-.242,2.017+j*4.79,1.997,3.227,2,'sash',transom=.217,sill=False)
  curtain(-19.06,.055,1.231,3.034,9.533,2,5,'ironLight','glass1',th=.077)
  box('grano',-19.091,-.208,6.016,3.122,.365,.591)
  box('silver',-15.136,-.262,3.718,4.117,.239,2.556)
  box('shade',-15.136,-.398,3.718,4.003,.087,2.441)
  for j,(a,b) in enumerate([(-11.636,-4.328),(-3.066,4.439),(5.763,13.226),(14.521,21.116)]):
   w=b-a;c=(a+b)/2
   if j<3:
    window(c,.073,6.437,w,3.398,6,'frame','glass1',.202,sill=False,th=.069)
    box('granodk',c,-.081,6.43,w+.123,.496,.068)
    box('grano2',c,-.052,8.112,.68,.451,3.311)
    for s in [-1,1]:
     for z in (6.834,7.355,7.883,8.472,9.123,9.579):
      box('cc',c,-.291,z,.666,.011,.013)
    for u in (a+.625,b-.625):box('ironLight',u,-.031,7.627,w/6,.141,.081)
   if j==0:
    box('red',c,.773,1.656,w,.386,.955)
    box('grano',c,.572,2.122,w,.487,.075)
    curtain(c,.714,2.133,w,3.275,6,2,'frame','milky',th=.068)
    box('grano2',c,.419,5.199,w,.849,.153)
   elif j==1:
    box('paper',c,.362,5.19,w,.967,.173)
    for s in [-1,1]:
     u=c+s*1.867
     glass_port(u,.733,BASE,3.732,4.039,2.774,2.887,None,87,1,'milky','sash')
     box('silver',u,.519,4.409,3.682,.114,.56)
     box('badgeblue',u,.438,4.409,3.593,.058,.47)
     text3('一层餐厅' if s<0 else '知辛堂',u,.4,4.391,.254,'paper','黑',1.194,.019)
    box('stairy',c,.258,BASE+.011,w,.058,.011)
    box('grano',c,.533,BASE-.067,w,1.398,.131)
    for u in [-2.016,2.314]:area_light(u,1.213,4.864,96,2.891,label='知辛堂门头')
   elif j==2:
    curtain(c,.758,1.209,w,4.112,6,2,'sash','glass2')
    box('grano2',c,.337,5.194,w,.84,.162)
   else:
    box('red',c,.233,BASE+2.331,w,.744,4.702)
    for u in [15.194,19.638]:
     box('red',u,.238,8.482,1.794,.753,4.704)
    glass_port(17.416,.263,6.06,2.653,3.766,2.183,2.769,None,83)
    box('red',20.516,.237,8.252,1.201,.772,4.527)
  for s in [-1,1]:
   pot(.708+s*4.35,-.861,1.215,.591,'hedge')
   pot(-12.143+s*1.196,-.897,1.215,.542,'hedge')
  # Recessed central doors, exterior raised floor and broad steps.
  lineslab(.093,-1.481,1.21,37.362,3.693,1.076,1.012,'mealstone',th=1.174)
  stone_steps(-1.517,-6.044,.064,34.199,2.72,1.146,8,'step')
  for u in [-18.689,15.628]:
   box('grano',u,-4.668,.453,.157,2.809,.729)
  with at(6.512,-1.679,1.21,-90):
   stairs(0,0,0,2.885,9.182,4.85,28,parapet=True,parapet_h=.821)
   for sx in [-1.567,1.567]:
    rail((sx,.107,1.047),(sx,9.173,5.891),.166,1.36,'ironLight',.049,0,cap=.057)
   for j in range(28):
    box('stairy',0,(j+.5)*9.182/28,(j+1)*4.85/28+.007,.111,9.182/28,.009)
  base('red',18.512,-1.891,1.16,5.851,3.945,4.766)
  box('step',18.512,-1.876,5.984,5.831,3.938,.152)
  for a,b in [((15.598,-3.637,6.063),(21.415,-3.637,6.063)),((21.415,-3.637,6.063),(21.415,-.169,6.063))]:rail(a,b,1.035,1.54,'ironLight',.056,2,True)
  for u in [18.062,18.914,19.787]:window(u,-3.966,1.884,.34,3.212,1,'deep','glass2',th=.037,sill=False)
  for u in [-3.834,4.877]:
   box('seal',u,-.191,3.677,.713,.151,.466)
   box('porchfloor',u,-.279,3.678,.698,.046,.422)
   text3('知辛堂',u,-.312,3.69,.138,'dormdark','楷',1.143,.022)
def stairflight(begin,end,z,rise,width=2.401):
 # climb in local Y, actual sawtooth shell beneath the flight
 n=15;dl=(end-begin)/n;dh=rise/n
 with at(0,begin,z):
  outline=[(0,-.216)]
  for i in range(n):
   outline+=[(dl*i,(i+1)*dh),(dl*(i+1),(i+1)*dh)]
   box('stairy',0,(i+.5)*dl,(i+1)*dh+.002,.097,dl,.004)
   box('stairy',0,i*dl-.002,(i+.5)*dh,.097,.004,dh)
   for s in [-1,1]:box('granodk',s*(width*.26),i*dl+.039,(i+1)*dh+.005,width*.46,.029,.009)
  outline.append((end-begin,rise-.21))
  with at(0,0,0,90):profile('mealstone',outline,-width/2,width)
  for sign in [-1,1]:
   x=sign*(width/2+.047)
   with at(x,0,0,90):
    profile('mealwood',[(0,-.226),(end-begin,rise-.226),(end-begin,rise+.903),(0,.903)],-.096,.192)
    profile('paper',[(0,-.337),(end-begin,rise-.337),(end-begin,rise-.157),(0,-.157)],-.104,.208)
   rail((x,0,.901),(x,end-begin,rise+.901),.227,1.696,'ironLight',.045,1,cap=.056)
def diningatrium():
 with mesh('知辛堂｜采光井、斜跑连梯和木饰面栏板',CX,CY):
  for j,(z,l) in enumerate([(1.21,6.06),(6.06,11.)]):
   rise=(l-z)/2
   with at(-2.987,0,z):
    x0=-1.352
    with at(x0,2.317):
     stairflight(0,4.613,0,rise)
    with at(-x0,6.93,0,180):
     stairflight(0,4.613,rise,rise)
    box('mealstone',0,-3.981,rise*2-.098,5.609,12.597,.196)
    box('mealstone',0,8.348,rise-.121,5.596,2.845,.242)
    for x in (-2.764,2.764):
     rail((x,6.938,rise),(x,9.733,rise),1.02,1.428,'ironLight',nbar=4)
    box('mealwood',0,9.718,rise+.361,5.612,.126,.964)
    rail((-2.76,9.659,rise+.831),(2.76,9.659,rise+.831),.227,1.432,'ironLight',.055,0)
    for xx in [-2.743,2.743]:
     box('mealwood',xx,-3.921,2*rise+.324,.136,12.341,1.11)
     rail((xx,-10.041,2*rise+.84),(xx,2.258,2*rise+.84),.247,1.432,'ironLight',nbar=1)
    if j==1:
     box('mealwood',-1.353,2.291,rise*2+.29,2.543,.116,1.093)
     rail((-2.701,2.288,rise*2+.825),(-.089,2.288,rise*2+.825),.274,1.22,'ironLight',.043,1)
    for sx in [-1,1]:
     box('mealwood',sx*2.744,8.313,rise+.302,.145,2.811,1.083)
  for j,z in enumerate([6.06,11.0]):
   for s in [-1,1]:
    rail((s*6.529,-10.254,z+.813),(s*6.529,10.254,z+.813),.274,1.441,'ironLight',.041,1)
    box('mealwood',s*6.564,0,z+.268,.338,20.761,1.132)
    box('ivory',s*6.564,0,z-.302,.379,20.811,.126)
    rail((-.072,s*10.291,z+.812),(6.43,s*10.291,z+.812),.267,1.44,'ironLight',.041,1)
    box('mealwood',3.177,s*10.377,z+.268,6.53,.348,1.143)
    box('ivory',3.193,s*10.387,z-.312,6.588,.363,.124)
    if s>0:
     box('mealwood',-3.214,s*10.383,z+.273,6.474,.347,1.148)
     rail((-6.431,s*10.297,z+.826),(-.081,s*10.297,z+.826),.278,1.492,'ironLight',.04,1)
   for x in [-25.199,-20.21,-15.131,-10.246,-6.297,0,6.297,10.246,15.131,20.21,25.199]:
    for y in [-18.771,-14.542,-10.977,-6.14,-2.126,2.126,6.14,10.977,14.542,18.771]:
     if abs(x)<9 and abs(y)<10.711:continue
     cyl('striplight',x,y,z-.328,.095,.082,10)
  for s in [-1,1]:
   for y in [-11.681,-4.021,4.051,11.681]:
    area_light(s*8.673,y,10.393,462,5.781,label='食堂二层天花')
    area_light(s*8.673,y,14.383,534,5.761,label='食堂三层天花')
  for y in [-6.097,0,6.055]:
   area_light(-3.13,y,10.12,264,3.42,label='楼梯散射')
  # open circulation strip next to the stairs, serving counter at its far end
  for x in [-7.229,7.229]:
   for y in [-10.913,10.913]:
    box('pale',x,y,8.303,.702,.689,14.401)
    box('grano3',x,y,1.442,.784,.777,.454)
  for sx in [-1,1]:
   for j in range(3):
    for i in range(8):
     with at(sx*27.942,-20.933+5.898*i,1.212+4.87*j,90 if sx<0 else -90):
      if sx>0 and (j==0 or abs(-20.933+5.898*i)<16):continue
      if sx>0 and j==1 and i==7:
       box('paper',-.792,.089,1.982,4.349,.223,4.934)
       curtain(-.792,-.048,.876,3.682,2.782,3,2,'silver','glass3')
       continue
      box('paper',0,.089,1.982,5.933,.223,4.934)
      curtain(0,-.048,.876,4.762,2.782,4,2,'silver','glass3')
  for z in [6.06,11.]:
   box('mealstone',-6.011,0,z-.079,.871,20.413,.156)
   box('mealstone',-.193,0,z-.087,.653,20.413,.173)
  with at(2.673,14.862,BASE):
   box('tablewhite',0,.396,.53,9.138,.971,1.047)
   box('mealtrim',0,.327,1.061,9.231,1.226,.064)
   box('schoolblue',0,.462,2.783,9.141,.186,.741)
   box('billboard',0,.318,2.783,9.06,.116,.671)
   text3('知辛堂',0,.223,2.821,.356,'wht','书',1.343,.043)
   for u in points(-4.481,4.481,5):
    box('ironLight',u,.424,1.767,.071,.068,1.936)
    for j in [-.314,.329]:box('chrom',u+j,.062,1.149,.477,.279,.117)
 for y in [-6.944,-3.551,-.113,3.481,6.911]:
  put('食堂联排餐桌',CX+3.191,CY+y,BASE)
 cam('97 知辛堂中庭及楼梯',(CX+6.973,CY-6.321,8.243),(CX-2.181,CY+5.154,6.022),19.097)
