"""体育馆。南面偏西的门、奖杯墙、西廊和两道内门按 B1 与探校视频交叉定位。"""
from openings import *
from flora import tree,bush,hedge,leafpack
from random import Random
rand=Random(58413)
X=-71.24;Y=106.80
F=.747
WEST=-22.08
FOY=-15.64
GW=18.56
GDEP=27.36
material('arena','E5DCCE',.63)
material('gymblue','19629C',.5)
material('gymdark','0B3359',.42)
material('gymgreen','299954',.49)
material('gymcrimson','8D3441',.6)
material('gymrelief','5C1C2B',.52)
material('gymred','842D41',.6)
material('gymnet','362831',.74)
def hall():
 with mesh('体育馆｜红砖外围、高窗与四角玻璃砖',X,Y):
  # South bay looking from the courts. No full-height wall behind either door.
  for s in [-1,1]:
   with at(0,GDEP*s,0,0 if s<0 else 180):
    if s<0:
     for a,b in [(-GW,FOY-2.382),(FOY+2.382,GW)]:
      box('red',(a+b)/2,.276,2.321,b-a,.552,4.663)
      box('grano3',(a+b)/2,.13,.617,b-a,.39,1.112)
     box('red',FOY,.867,4.35,4.77,1.744,.541)
     box('red2',FOY,-.132,4.354,5.24,.285,.124)
     for t in [-10.78,-5.12,4.22,10.42,15.7]:
      window(t,-.042,1.21,1.592,2.75,2,'sash','glass2',.165,th=.06)
     badge(FOY-2.694,-.028,3.002,'体育馆',.573)
     for v in (-1,1):box('red',FOY+v*2.532,.961,2.265,.3,1.947,4.53)
     glass_port(FOY,1.763,F,4.762,3.351,2.478,2.316,'doorline',81)
     box('paper',FOY,1.006,4.071,4.77,1.589,.072)
     box('striplight',FOY,.271,4.027,.351,.29,.065)
     for u,mat in [(-2.09,'teal'),(-1.705,'crimson')]:
      base(mat,FOY+u,.342,F,.372,.493,.742)
      box('charcoal',FOY+u,.342,F+.68,.374,.5,.108)
      box('silver',FOY+u,.342,F+.765,.4,.53,.054)
     with at(FOY+2.357,.923,F,-90):
      box('paper',0,0,1.766,1.449,.029,.865)
      box('badgeblue',0,-.018,2.147,1.453,.022,.127)
      for i in range(6):box('cc2',0,-.02,1.937-.091*i,1.21,.021,.012)
    else:box('red',0,.243,2.315,GW*2,.486,4.637)
    box('red',0,.231,8.945,GW*2,.462,8.63)
    for u in (-GW+.14,GW-.14):box('red',u,2.164,6.66,.28,4.35,13.32)
    curtain(0,.38,13.261,GW*2,1.926,22,1,'ironLight','darkglass',th=.102)
    box('cc',0,.272,13.261,GW*2+.092,.565,.147)
    box('vent',0,.106,15.107,GW*2,.65,.152)
  for s in (-1,1):
   with at(s*23.47,0,0,90*s):
    if s==1:box('red',0,.241,2.282,37.872,.481,4.576)
    box('red',0,.26,8.932,37.87,.51,8.78)
    box('red2',0,-.117,4.761,37.92,.3,.164)
    box('red',0,-.05,4.561,37.92,.268,.164)
    box('paper',0,.97,4.525,37.92,2.013,.103)
    curtain(0,.531,13.298,37.88,1.891,19,1,'ironLight','darkglass',th=.108)
    box('cc',0,.276,13.34,38.01,.611,.164)
    box('vent',0,.297,15.097,38.0,.751,.116)
    for u in [-12.225,-4.09,4.09,12.225]:
     for dx in (-1.61,1.61):
      window(u+dx,-.037,6.279,.89,5.29,1,'ironLight','glass2',.44,deep=.05,th=.066)
      for zz in [7.983,9.85]:
       box('frame',u+dx,-.189,zz,1.041,.414,.094)
     for dx in (-.466,.466):box('deep',u+dx,-.04,8.96,.13,.084,5.225)
     box('red2',u,-.024,8.96,.582,.114,5.228)
    for end in [-1,1]:
     box('red',end*18.836,1.04,8.917,.2,2.153,8.78)
     box('red',end*20.842,2.217,12.87,4.201,.285,1.027)
     box('red',end*21.91,4.993,12.836,5.764,.324,1.031)
  # Corner stair volumes sit back from both brick faces. The west corners are visible from the road.
  for sx in (-1,1):
   for sy in (-1,1):
    px=sx*20.944;py=sy*21.01
    base('cc',px,py,.023,4.842,4.33,12.158)
    box('cc2',px,py,12.272,5.055,4.557,.225)
    box('granodk',px,py,12.374,5.211,4.691,.071)
    with at(px,py+sy*2.214,0,180 if sy>0 else 0):
     for j in range(3):
      glassblocks(-.58,0,.761+j*3.763,3.07,3.576)
      window(1.43,-.027,.773+j*3.763,.918,3.533,1,'ironLight','glass2',.35,th=.065)
    with at(px+sx*2.456,py,0,90*sx):
     gridwall('grano2',-1.514,-.019,.078,1.31,12.17,2,11)
     for j in range(3):
      glassblocks(.979,0,.761+j*3.763,2.115,3.576)
      window(-.482,-.033,.776+j*3.763,.716,3.535,1,'ironLight','glass2',.38,th=.081)
  for v in (-1,1):
   box('red2',-18.285,21.055*v,11.405,1.07,4.72,3.842)
   box('red2',-20.981,18.773*v,11.405,4.86,.64,3.842)
def plaza():
 with mesh('体育馆｜球场侧门前踏步与边坡',X,Y):
  lineslab(FOY,-26.876,F,5.228,3.21,1.24,.847,'grano',th=.713)
  stone_steps(FOY,-29.703,.224,5.295,1.225,F-.224,3,'grano')
  for sx in (-1,1):box('grano3',FOY+sx*2.709,-29.11,.253,.135,1.302,.407)
  box('brickwalk',FOY,-30.574,.151,5.473,1.808,.146)
  with at(FOY-2.714,-28.904,0,180):
   profile('grano',[(0,.045),(5.86,.045),(5.86,.143),(0,F)],-.862,1.718)
   for sy in [-.839,.839]:
    rail((0,sy,F),(5.86,sy,.139),.87,1.31,'silver',.043,0,pickets=True)
  with at(FOY,-32.101,.068):
   quad('brickwalk',(-2.736,0,0),(2.736,0,0),(2.736,.674,.151),(-2.736,.674,.151))
  hedge(FOY+3.456,-28.416,17.452,-28.416,1.063,1.856,'hedge',.106)
  box('grano3',2.587,-29.555,.227,29.51,.312,.392)
  hedge(-24.332,-27.086,-19.031,-27.086,.763,1.015,'hedge2',.1)
  for x in (-10.52,-.4,9.74,15.653):
   tree(X+x,Y-28.19,11.73,4.24,'香樟',.23)
  tree(X-21.31,Y-26.33,11.19,3.562,'银杏',.145)
  area_light(FOY,-30.15,5.51,399,6.25,(.95,.976,1),(0,1,-.57),'南侧林下')
 with mesh('体育馆｜西门铺地、台阶和花台',X,Y):
  # The west elevation faces the open apron, with five steps in the middle.
  with at(WEST,0,0,-90):
   lineslab(0,-6.575,.092,36.927,12.83,.42,2.,'pathstone',th=.093)
   for h in range(-15,16):
    for j in range(3):
     box('grano3',h*1.104+(.3 if j==0 else 0),-3.8-j*3.143,.097,.27,rand.uniform(.74,1.791),.012)
   lineslab(0,-1.071,F,36.544,2.225,1.16,.721,'porchfloor',th=.733)
   stone_steps(0,-4.163,.103,9.244,1.982,F-.103,5,'porchfloor')
   for s in (-1,1):
    stone_steps(11.414*s,-4.03,.103,11.831,1.858,F-.103,5,'porchfloor')
    for u in [s*5.877,s*15.041]:
     base('grano3',u,-3.533,.085,2.549,3.181,.575)
     box('grano',u,-3.543,.692,2.659,3.28,.101)
     base('dirt',u,-3.539,.725,2.393,3,.04)
     for i in range(8):
      for side in (-1,1):
       v=side*1.384
       x=u+(i-3.5)*.298
       cyl('terracotta',x,-3.53+v,.738,.097,.157,9,.147)
       sphere('hedge',x,-3.53+v,.954,.164,.162,.143,7,4,jitter=.16)
       for a in range(3):sphere('pink4' if i%3 else 'pink3',x+rand.uniform(-.101,.101),-3.53+v+rand.uniform(-.072,.072),1.084+rand.uniform(-.05,.073),.057,.052,.092,5,3)
     cyl('bark',u,-3.366,.74,.109,3.271,10,.054)
     for iz,(r,z) in enumerate([(1.02,1.643),(.834,2.419),(.699,3.105),(.388,3.823)]):
      sphere('leaf21',u,-3.37,z,r,r,r*.38,10,5,True,.114)
      leafpack((u,-3.37,z),(r,r,.41*r),2,246+iz,530,.098)
   area_light(1.4,-6.1,7,356,8,(1,.95,.88),(0,1,-.37),'西门石阶反光')

def cup(x,y,z,h,style):
 with at(x,y,z):
  col=['gold2','chrom','brass'][style%3]
  base('seal',0,0,0,.535*h,.375*h,.184*h)
  box('gold',0,-.192*h,.091*h,.354*h,.017*h,.078*h)
  cyl(col,0,0,.18*h,.212*h,.122*h,n=12,top=.081*h)
  cyl(col,0,0,.302*h,.062*h,.257*h,n=12)
  cyl(col,0,0,.48*h,.096*h,.384*h,n=14,top=.296*h)
  cyl(col,0,0,.858*h,.316*h,.059*h,n=14)
  cyl(col,0,0,.916*h,.272*h,.038*h,n=14,top=.26*h)
  for s in (-1,1):
   p=[(s*a*h,0,b*h) for a,b in [(.237,.84),(.399,.88),(.398,.721),(.157,.573)]]
   path3(col,p,.026*h,n=6)
def ribbon(x,y,z,w,h):
 with at(x,y,z):
  for i,color in enumerate(['blue','court4','fitness','yellow','scarlet']):
   def shape(t):return .31+.041*i+sin(6.3*t+i*.16)*.116+.164*t
   for j in range(23):
    u=j/23;v=(j+1)/23
    y=-.007*i
    l=(.158 if i==0 else .05)
    quad(color,(w*u,y,(shape(u)-l)*h),(w*v,y,(shape(v)-l)*h),(w*v,y,shape(v)*h),(w*u,y,shape(u)*h))
def awards():
 with mesh('体育馆｜南门厅、波纹装饰与奖杯陈列',X+FOY,Y,F):
  lineslab(0,-19.179,0,5.746,13.391,1.17,.962,'hallfloor',th=F-.071)
  box('hallfloor',-3.183,-14.628,-.216,.666,4.476,.432)
  box('hallfloor',-2.119,-12.438,-.16,2.873,.213,.319)
  box('arena',0,-19.185,3.46,5.83,13.421,.18)
  box('arena',0,-24.572,3.358,4.89,2.072,.103)
  for s in [-1,1]:
   with at(2.366*s,-21.246,0,-90*s):
    gridwall('stairporcelain',0,0,0,8.813,3.357,6,5)
    box('stairedge',0,-.012,.054,8.793,.045,.108)
    ribbon(-4.15,-.024,.28,8.413,1.68)
    if s<0:
     text3('发展体育运动',.46,-.039,2.562,.365,'sign','书',1.17,.043)
     text3('增强人民体质',-.74,-.039,2.019,.365,'sign','书',1.17,.043)
    else:
     for u in (-2.339,0,2.339):
      box('silver',u,-.015,2.54,1.71,.039,.543)
      box('gymblue',u,-.042,2.54,1.63,.024,.479)
      for a in points(-.69,.69,13):box('paper',u+a,-.064,2.479,.064,.024,.166)
   if s>0:
    with at(2.366,-14.88,0,-90):
     gridwall('stairporcelain',0,0,0,4.31,3.353,3,5)
     ribbon(-2.09,-.023,.11,4.178,1.67)
     for u in [-1.11,.617]:box('wood',u,-.043,2.645,1.293,.074,.479)
  with at(0,-12.824):
   base('arena',0,.14,0,4.846,.32,3.457)
   box('stairedge',0,.021,.064,4.843,.138,.127)
   for row,(lev,width) in enumerate([(0.714,3.688),(1.207,3.88),(1.823,4.427),(2.374,4.63)]):
    for i in [-2,-1,0,1,2]:
     u=i*.881
     z=lev+(.068 if i%2==row%2 else -.048)
     if i==0 and row==1:z+=.081
     box('ivory',u,-.156,z,.901,.33,.057)
     if row>=2 and (i==0 or (row+i)%2):
      box('seal',u,-.101,z+.182,.475,.051,.302)
      box('gold',u,-.137,z+.182,.424,.024,.258)
      for q in (-.067,.055):box('wood',u,-.154,z+.184+q,.34,.013,.021)
     else:cup(u,-.222,z+.035,.332+.134*rand.random(),i+row)
   for col in range(5):
    u=col*1.062-2.124
    cyl('brass',u,-.861,.01,.148,.047,13,.117)
    cyl('brass',u,-.861,.047,.031,.901,n=9)
    sphere('gold',u,-.861,.968,.064,.064,.064,9,4)
    if col<4:
     path3('velvet',[(u+t*1.062,-.861,.907-.379*sin(t*pi)) for t in points(0,1,16)],.023,n=6)
   for u in points(-1.64,1.64,4):cyl('striplight',u,-.651,3.28,.097,.097)
  for yy in (-23.46,-20.51,-17.28,-14.31):
   box('striplight',0,yy,3.337,.56,.661,.075)
   area_light(0,yy,3.238,107,2.42,label='南馆厅')
  area_light(0,-14.54,2.822,126,2.18,(1,.96,.86),(0,1,-.541),'奖杯照明')
  # Shared corner between the entrance and the west corridor, open on both axes.
  box('paper',-3.003,-17.037,1.65,1.322,.368,3.391)
  box('paper',-2.159,-17.959,1.801,.504,2.161,3.632)
  with at(-1.906,-17.964,0,90):gridwall('stairporcelain',0,0,0,2.183,3.414,2,5)
  box('paper',-.016,-11.978,3.932,4.742,1.231,.89)
  box('paper',-2.488,-12.923,1.65,.196,.798,3.575)
  box('paper',-.016,-11.978,1.62,4.742,1.231,3.44)
def lobby():
 # Movement along the west facade is north-south. Inside, two pairs of doors face the court.
 with mesh('体育馆｜西门玻璃廊与红砖柱',X+WEST,Y,F,-90):
  lineslab(0,2.08,0,37.72,4.16,1.151,.927,'hallfloor',th=F-.079)
  for u in (-7.3,7.3):
   box('porchfloor',u,4.316,-.197,3.261,.346,.394)
   box('chrom',u,4.455,.006,3.235,.091,.012)
  box('paper',0,2.21,3.796,37.871,4.66,.168)
  for u in points(-18.45,18.45,6):
   box('red',u,-.391,1.852,.741,1.134,3.719)
   box('red2',u,-.349,.09,.784,1.289,.172)
   box('striplight',u,-1.009,2.447,.194,.081,.408)
  for u in (-14.76,-7.38,7.38,14.76):
   glass_bay(u,.104,0,6.654,3.684,5,'sash','milky',2,'doorline')
  glass_port(-.012,.103,0,6.64,3.696,2.652,2.487,'doorline',-81,2)
  for u in [-1.458,1.458]:
   for v in (-.061,.061):rod('silver',(u+v,-.044,.538),(u+v,-.044,1.756),.026)
  box('sash',0,.065,2.49,6.66,.18,.067)
  for s in (-1,1):
   with at(s*18.699,2.106,0,-90*s):
    gridwall('ivory',0,0,0,4.29,3.72,5,5)
    box('ironLight',0,-.063,1.29,2.39,.09,2.589)
    for u in (-.557,.557):box('cc2',u,-.129,1.232,1.098,.06,2.463)
    ribbon(-1.924,-.059,2.511,3.842,1.075)
   for u in [2.056,5.523,8.273,12.535,15.672]:
    box('striplight',u*s,2.178,3.688,.337,1.26,.068)
    box('paper',u*s,-.631,3.664,.542,.51,.069)
    area_light(u*s,1.879,3.493,68,2.341,label='西馆廊')
    area_light(u*s,.283,2.224,89,2.452,(.859,.921,1),(0,1,-.53),'西窗反射光')
  # Interior portal pair, openings match those in the auditorium wall.
  for a,b in [(-18.85,-8.872),(-5.728,5.728),(8.872,12.372),(16.87,18.87)]:
   box('lacquer',(a+b)/2,4.322,1.858,b-a,.337,3.727)
   box('gymred',(a+b)/2,4.119,1.796,b-a,.094,3.596)
   box('gymrelief',(a+b)/2,4.043,1.856,b-a,.066,1.23)
   box('rafter',(a+b)/2,3.943,3.459,b-a,.341,.27)
   for x in centers(a+.11,b-.11,max(1,int((b-a)/.662))):
    cyl('striplight',x,3.872,3.296,.049,.021,n=9)
   # A sequence of low-relief athletes, running, leaping and reaching.
   for j,x in enumerate(centers(a+.31,b-.31,max(1,round((b-a)/1.39)))):
    with at(x,3.982,1.84):
     w=sin(j*1.22);u=cos(j*1.47)
     sphere('gymrelief',.088,.0,.401,.078,.041,.078,9,5)
     beam('gymrelief',(.045,.0,.303),(-.051,.0,-.064),.09,.118)
     for s in [-1,1]:
      path3('gymrelief',[(.043,0,.263),(s*.228,0,.21+.18*w*s),(s*.396,0,.282+u*s*.199)],.034,n=6)
      path3('gymrelief',[(-.051,0,-.044),(s*.217,0,-.21+u*s*.122),(s*(.3+.093*w),0,-.461+.059*w*s)],.043,n=6)
  for u in [-7.3,7.3]:
   box('arena',u,4.306,3.276,3.157,.489,.866)
   for s in [-1,1]:box('grano2',u+s*1.651,4.163,1.524,.159,.682,3.048)
   open_pair(u,3.963,0,3.142,2.834,-154,'cc2')
  with at(-.091,3.42,0,-5):
   for sx in [-1.146,1.146]:
    box('ironLight',sx,0,.949,.044,.052,1.898)
    box('ironLight',sx,0,.093,.048,.531,.052)
    for sy in [-.201,.201]:sphere('iron',sx,sy,.057,.057,.029,.057,8,4)
   box('silver',0,0,1.339,2.292,.084,1.162)
   box('chalk',0,-.046,1.339,2.238,.021,1.117)
   box('silver',0,-.093,.809,2.242,.144,.043)

material('gymcarpet','A62A3E',.75,0,'fabric')
material('gymstand','402B24',.48,0,'wood')
material('gymalum','D7D4C9',.58,.18)
material('hallsky','DEECF1',.43,.04,'clear')
material('plankmaple','D99C62',.52)
def seating(north):
 # Local X increases to the right when seen from the pitch.
 s=1 if north else -1
 with mesh('体育馆｜'+('北看台、排球幕布' if north else '南看台、收拢的活动席'),X,Y,F,0 if north else 180):
  left=-16.88 if north else -16.95
  right=16.88 if north else 12.636
  c=(left+right)/2;span=right-left
  with at(c,0):
   # The retracted tiers are tucked under the overhang.
   box('seal',0,16.201,1.538,span,4.115,3.086)
   for j in range(8):
    box('gymstand',0,14.009-j*.081,.235+.346*j,span,.24,.242)
    box('walnut',0,13.982-j*.081,.347+.346*j,span,.342,.046)
   box('arena',0,16.572,3.014,span+.24,6.956,.335)
   gridwall('ivory',0,13.01,2.844,span+.288,1.118,round(span/.67),2,.267,'pale')
   rail((-span/2,13.157,3.852),(span/2,13.157,3.852),.462,1.246,'ironLight',.043,1)
   for end in [-1,1]:
    rail((end*span/2,13.168,3.161),(end*span/2,14.694,3.161),1.12,1.,'ironLight',.045,4)
   # individual shell seats in three sections separated by stepped red aisles
   for row in range(9):
    y=14.839+row*.859;z=3.618+row*.426
    box('grano2',0,y,(z+2.65)/2,span,.86,z-2.65)
    for k in (-1,0,1):
     a=[-span/2+.24,-5.23,6.701][k+1];b=[-6.701,5.23,span/2-.24][k+1]
     color='gymblue' if not k else 'gymgreen'
     box(color,(a+b)*.5,y,z,b-a,.861,.033)
     box(color,(a+b)*.5,y-.42,z-.193,b-a,.053,.432)
     for x in centers(a,b,max(2,round((b-a)/.547))):
      box(color,x,y+.051,z+.113,.512,.445,.213)
      box(color,x,y+.027,z+.233,.506,.482,.069)
      beam(color,(x,y+.236,z+.218),(x,y+.295,z+.473),.086,.486)
    for side in [-1,1]:
     x=5.955*side
     for y0,z0 in [(y-.214,z-.209),(y+.214,z+.005)]:
      box('gymcarpet',x,y0,z0-.09,1.484,.431,.239)
      box('gymcarpet',x,y0-.196,z0-.195,1.455,.078,.419)
     for j in [-1,1]:
      box('arena',x+j*.755,y,z+.124,.164,.859,.667)
   for side in [-1,1]:
    for x in (side*5.232,side*span/2):
     rail((x,14.51,3.84),(x,22.241,7.642),.802,1.286,'ironLight',.053,2)
    box('ivory',side*span/2,18.213,3.51,.177,9.971,1.381)
    box('grano2',side*5.962,22.461,6.712,1.47,.9,1.156)
   box('arena',0,22.461,6.727,span,.89,1.06)
  if north:
   for j in range(87):
    x=-5.78+11.56*j/87
    a=.06*cos(j*1.19);b=.06*cos((j+1)*1.19)
    quad('gymblue',(x,12.872+a,.024),(x+11.56/87,12.872+b,.024),(x+11.56/87,12.872+b,4.911),(x,12.872+a,4.911))
   box('gymblue',0,12.946,4.909,11.64,.221,.109)
   with at(0,12.763,2.551,0):
    # Six curved panels of the volleyball emblem
    with at(0,0,0):
     for j in range(72):
      a=tau*j/72;b=tau*(j+1)/72
      tri('gymdark',(0,0,0),(2.005*cos(a),0,2.005*sin(a)),(2.005*cos(b),0,2.005*sin(b)))
      tri('yellow',(0,-.018,0),(1.582*cos(a),-.018,1.582*sin(a)),(1.582*cos(b),-.018,1.582*sin(b)))
     for j in range(3):
      t0=pi/6+j*tau/3
      for r0 in (.014,.648):
       path3('gymdark',[(sin(t0+.471*t)*t*1.585,-.032,cos(t0+.471*t)*t*1.585) if r0<.1 else ((1.583-.3*t)*sin(t0+.471+.8*t),-.032,(1.583-.3*t)*cos(t0+.471+.8*t)-.733*t) for t in points(.0,1.,16)],.047,n=6)
    text3('中国',-3.475,-.017,.084,.668,'paper','黑',1.38,.026)
    text3('排协',3.475,-.017,.084,.668,'paper','黑',1.38,.026)
    box('gymdark',0,.0,-2.12,11.557,.066,.175)
   for j in range(5):
    box('gymstand',(j-2)*1.871,12.183,.41,1.856,.754,.832)
    box('mahogany',(j-2)*1.871,12.172,.853,1.885,.775,.072)
  # Short stacks of plastic stools, as seen under the gallery.
  for j in range(2 if north else 14):
   x=left+1.053+j*.454
   color=['gymcarpet','gymgreen','gymcrimson','gymblue'][j//4%4]
   stack(color,x,12.717,0,rand.randint(5,12))
def stack(color,x,y,z,n):
 with at(x,y,z):
  for i in range(n):
   box(color,0,0,.418+i*.084,.371,.336,.07)
  for a in [-1,1]:
   for b in [-1,1]:
    beam(color,(a*.173,b*.16,.029),(a*.123,b*.116,.4+n*.084),.072)
def arena():
 from sports import line,outline,basketball_lines
 with mesh('体育馆｜枫木运动地板与羽毛球网',X,Y,F):
  wall('sportsfloor',-17.625,-12.611,-.683,19.942,22.942,0)
  wall('sportsfloor',-13.029,-22.999,-.682,19.94,-12.611,0)
  for k in range(5):
   a=-17.612+k*7.44
   for y in [-10.74,10.74]:
    box('plankmaple',a+3.726,y,.001,7.455,.031,.002)
  with at(0,0,0,-90):basketball_lines(.006,'gymcrimson',False,True)
  outline(-9,-4.5,9,4.5,.011,.053,'gymdark')
  for x in [-3,3]:line(x,-4.5,x,4.5,.01,.053,'gymdark')
  for j in [-1,0,1]:
   for k in [-1,1]:
    with at(k*7.846,7.195*j,.014):
     outline(-6.702,-3.049,6.702,3.049,.001,.042,'paper')
     for s in (-1,1):
      for x in [1.98,5.944]:line(s*x,-3.05,s*x,3.05,.002,.042,'paper')
      line(1.98*s,0,6.702*s,0,.004,.042,'paper')
      line(-6.702,s*2.589,6.702,s*2.589,.002,.042,'paper')
      if j==1 and k>0:continue
      rod('yellow',(0,s*3.136,0),(0,s*3.136,1.552),.033,n=7)
      box('gymnet',0,s*3.194,.058,.334,.35,.118)
     if j==1 and k>0:continue
     for i in range(11):beam('gymnet',(0,-3.12,.796+i*.074),(0,3.12,.796+i*.074),.009)
     for t in points(-3.12,3.12,91):beam('gymnet',(0,t,.801),(0,t,1.535),.008)
     beam('paper',(0,-3.135,1.535),(0,3.135,1.535),.039)
  area_light(0,0,13.688,3947,11.54,(1,.983,.91),label='体育馆顶光')
  for x in [-11,11]:
   for y in [-15,-5,5,15]:area_light(x,y,13.301,1618,8.31,(.957,.971,1),label='体育馆天光')
 with mesh('体育馆｜西侧高窗、东侧长廊和声学墙板',X,Y,F):
  # West side: continuous upper gallery, open doorways at court level
  with at(-17.565,0,0,90):
   for a,b in [(-12.63,-8.871),(-5.729,5.729),(8.871,22.94)]:
    gridwall('arena',(a+b)/2,0,0,b-a,3.677,round((b-a)/1.414),5,.19,'pale')
    box('seal',(a+b)/2,-.012,.07,b-a,.059,.148)
   for u in [-7.3,7.3]:
    box('arena',u,-.021,3.258,3.18,.313,.841)
    box('silver',u,-.081,2.847,3.39,.259,.116)
    for s in [-1,1]:box('silver',u+s*1.643,-.064,1.411,.149,.254,2.831)
    for s in [-1,1]:stack('gymblue' if s>0 else 'gymcrimson',u+s*2.638,-.503,0,6)
   gridwall('arena',.1,0,3.677,45.78,1.818,37,2,.25,'pale')
   for a in range(5):
    x=(a-2)*7.1
    curtain(x,-.041,5.474,6.611,5.141,6,4,'sash','milky',th=.087)
    curtain(x,.56,5.504,6.588,5.097,6,4,'sash','glass3',th=.063)
    box('arena',x-3.547,.088,8.059,.498,.656,5.202)
    area_light(x,-.654,8.743,587,5.436,(.842,.931,1),(0,-1,-.644),'体育馆高窗')
   box('arena',17.743,.088,8.059,.51,.66,5.202)
   for side in [-1,1]:
    box('arena',20.4*side,.1,8.054,5.08,.38,5.212)
   box('arena',0,.064,11.67,45.92,.483,2.154)
   box('ivory',0,-.223,10.691,45.92,.52,.242)
  with at(19.458,0,0,-90):
   gridwall('arena',0,.0,0,46.064,5.46,33,8,.377,'pale')
   for x in [-16,-13.97,13.97,16]:
    for z in (3.625,4.764):
     box('sash',x,-.042,z,.753,.084,.504)
     for i in range(6):box('ironLight',x,-.099,z+(i-2.5)*.069,.757,.093,.022)
   box('arena',0,1.81,5.325,45.67,3.633,.357)
   box('ivory',0,3.399,8.765,45.83,.303,7.012)
   for i in range(8):
    u=(i-3.5)*4.066
    curtain(u,3.148,5.622,1.328,5.55,2,5,'ironLight','hallsky',th=.066)
    box('ivory',u+2.036,1.683,8.976,.519,3.486,7.251)
    area_light(u,2.873,9.493,279,2.247,(.856,.933,1),(0,-1,-.67),'东长廊')
   rail((-16.446,.11,5.492),(16.446,.11,5.492),1.022,1.631,'ironLight',.043,5)
   for s in [-1,1]:box('arena',19.687*s,.381,9.,6.944,.939,7.042)
   box('arena',0,.133,11.974,45.973,.465,1.606)
   box('arena',0,.118,11.19,45.92,.971,.219)
  for sign in [-1,1]:
   with at(.9,sign*22.85,0,180 if sign==-1 else 0):
    gridwall('arena',0,0,3.516,37.245,9.175,29,12,.3,'pale')
    for u in [-10.41,10.41]:
     box('gymcarpet',u,-.128,8.573,1.056,.256,2.501)
     box('gymstand',u,-.288,8.551,.897,.097,2.253)
  for ang,w,d in [(90,45.86,17.588),(-90,45.86,19.476),(0,37.13,22.863),(180,37.13,22.863)]:
   with at(.0 if ang%180 else .912,0,0,ang):
    for i,u in enumerate(centers(-w/2,w/2,5)):
     curtain(u,d,12.562,w/5-.52,1.977,6,2,'ironLight','hallsky',th=.064)
     box('arena',u-w/10,d,13.543,.539,.436,2.087)
    box('arena',0,d,12.669,w,.615,.269)
    box('arena',0,d,14.451,w,.576,.257)
  for side in [-1,1]:
   box('arena',.951,side*22.566,12.106,37.06,.609,1.207)
  for y in points(-18.51,18.51,10):
   for x in points(-17,17,9):
    if y<18:beam('pale',(x,y,13.913),(x+1.577,y+4.115,15.449),.077)
 seating(True);seating(False)
def cameras_gym():
 cam('17 体育馆看台',(X+9.96,Y+17.642,7.194),(X-1.3,Y-.72,3.853),20.6)
 cam('18 篮球场与体育馆',(-45.16,8.7,26.1),(-74.53,87.5,3.5),27)
 cam('69 体育馆西廊',(X-20.12,Y-13.61,2.291),(X-19.48,Y+2.55,2.418),21.7)
 cam('73 体育馆球场侧门',(X-16.45,Y-38.227,1.765),(X+FOY,Y-26.181,3.07),24.25)
 cam('74 体育馆奖杯墙',(X+FOY+.214,Y-20.088,2.263),(X+FOY,Y-12.759,2.091),20.9)
 cam('75 体育馆西门',(X-34.962,Y+1.612,1.711),(X-22.01,Y+.057,3.633),23.1)
 cam('91 体育馆场内',(X-14.665,Y-6.851,2.42),(X+6.768,Y+2.139,5.4),18.8)
 cam('92 体育馆北看台',(X+6.239,Y-9.442,2.496),(X+.707,Y+11.327,4.62),21.7)
