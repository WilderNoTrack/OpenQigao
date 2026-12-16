"""校园商店。红旗取景来自第一人称视频，舞东风按实拍可见的红白绿灯箱、冷柜和弯路设计。
货品、价签和不在公开画面内的陈设作概括表达。"""
from openings import *
from flora import tree,bush,hedge,leafpack
from residences import XWEST,XEAST,REDFACE,WUFACE,SHOPW,GF
from random import Random
rs=Random(4388331)
material('flagred','BD001B',.68,.04)
material('shopglass','759CA3',.116,.097,'clear')
material('flagblue','074AA5',.66,.04)
material('wugreen','00624A',.56,.031)
material('wured','BD1219',.67,.04)
material('wusilver','F7F7F0',.26,.08)
material('storeoak','C68745',.44,0,'wood')
material('fridge','303535',.23,.27)
material('entrytile','BBADA1',.61,.06,'cement')
material('tablewhite','ECE5D4',.38,.15)
material('marketlight','FFF3DF',.18,.06,'lamp')
material('shopdark','242129',.64,.06)
material('shopfloor','CDC8BB',.26,.12)
material('regal','946437',.38,.22)
material('shopred','BC1A26',.36,.12)
material('shopcard','F4D56B',.43)
material('marketchrome','9DA49F',.22,.62)
material('marketcase','545659',.35,.23)
material('shelfsteel','D9CCB3',.47,.11)
material('checkout','F1CC8B',.41,.03,'wood')
material('greenpath','8A9186',.83,0,'stone')
stock=['5D842B','247AA3','D32326','2E396D','C77932','BA7624','E2CF88','D69296','9982BD','9DBFBA','612D20','DD8722','F7D345','E7E6D3','F0EBDE','60AD65','A02C43','4F9493','F5C69E','95BED4','F7EA6C','DF5C33','589EBD','FBF2D7']
for i,k in enumerate(stock):material('stock'+str(i),k,.34,.08)
def package(idx):return 'stock'+str(idx%len(stock))
from campus_config import load_shops

_shops = load_shops(SHOPW)
RDOOR = _shops['红旗连锁']['入口中心']
WDOOR = _shops['舞东风']['入口中心']
def wupath():
 return spline([(-1.314,-13.194),(-1.341,-11.092),(-.694,-8.126),(1.713,-5.736),(3.882,-3.532),(WDOOR,-2.312),(WDOOR,-.444)],8)
RECESS=1.136
SUP=.362
GZ=3.371
def redlogo(u,v,h,size):
 with at(u,v,h):
  # The folded pennant motif and bilingual fascia are separate raised pieces.
  w=size
  for a,col in [(0.,'paper'),(.154,'wusilver')]:
   profile(col,[(-.44*w,(.102-a)*w),(-.097*w,(.279-a)*w),(.207*w,(.167-a)*w),(.441*w,(-.136-a)*w),(.119*w,(-.017-a)*w),(-.097*w,(.084-a)*w),(-.319*w,(-.067-a)*w)],-.018-a*.067,.022)
def lightbox(red):
 w=SHOPW;accent='flagred' if red else 'wured'
 mid=-1.446 if red else -4.271
 z=3.956
 with at(0,-.165,z):
  box('chrom',0,.023,0,w,.455,1.169)
  box('wusilver',0,-.232,.0,w-.023,.087,1.043)
  if red:
   for s in (-1,1):box('flagblue',0,-.285,.362*s,w,.064,.127)
   box(accent,0,-.297,0,w,.067,.332)
  else:
   box('wugreen',0,-.289,-.294,w,.064,.186)
   box(accent,0,-.297,.129,w,.079,.436)
  area_light(mid,-1.937,.364,38 if red else 16,3.62,(1,.938,.872),(0,1,-.147),'招牌补光')
  for s in [-1,1]:
   box('silver',0,-.274,.552*s,w+.034,.169,.053)
   box('marketlight',0,-.356,.504*s,w,.039,.029)
  for x in points(-w/2,w/2,15):
   box('wusilver',x,-.346,0,.055,.057,1.039)
  if red:
   box('paper',mid,-.369,0,4.128,.076,1.042)
   box('flagred',mid,-.419,0,4.034,.073,.949)
   box('paper',mid-1.002,-.468,0,.052,.042,.965)
   redlogo(mid-1.516,-.471,.021,.873)
   text3('红旗连锁',mid+.491,-.467,.125,.542,'wht','牌',1.267,.052,stretch=1.04)
   text3('Hong   Qi   Chain',mid+.51,-.466,-.289,.183,'yellow','英',.874,.036)
  else:
   box('wht',mid,-.367,0,3.682,.073,1.037)
   box('wugreen',mid,-.413,-.441,3.67,.068,.108)
   text3('舞东风',mid,-.415,.053,.729,'wured','黑',1.175,.031,stretch=1.147)
  for a in points(-10.721,10.728,5):
   box('marketlight',a,-.235,-.577,2.042,.106,.034)
def conditioner(x,y):
 with at(x,y,.166):
  box('grano3',0,0,.039,1.131,.613,.111)
  box('pale',0,0,.731,1.083,.502,1.287)
  box('wusilver',0,0,1.392,1.121,.526,.047)
  box('silver',.362,-.253,.743,.044,.04,1.209)
  box('flagblue',.434,-.264,1.256,.086,.023,.071)
  for zz in (.446,1.063):
   rod('marketcase',(-.105,-.263,zz),(-.105,-.287,zz),.291,n=23)
   for i in range(4):
    ang=i*tau/4+.36
    def q(t,r):return(-.104+sin(ang+t)*r,-.302,zz+cos(ang+t)*r)
    quad('sash',q(0,.025),q(.42,.234),q(.929,.244),q(.609,.028))
   for rr in [.114,.174,.229,.269]:
    path3('ironLight',[(-.105+rr*cos(a),-.319,zz+rr*sin(a)) for a in points(0,tau,24)],.008,n=4)
   for i in range(4):
    ang=.19+i*pi/4
    beam('ironLight',(-.105+.286*cos(ang),-.319,zz+.286*sin(ang)),(-.105-.286*cos(ang),-.319,zz-.286*sin(ang)),.016)
   rod('silver',(-.105,-.314,zz),(-.105,-.356,zz),.052,n=11)
  path3('grano',[(.394,.079,1.012),(.704,.072,.931),(.754,.227,.501),(.75,.841,.145)],.043,n=8)
def front(red):
 # Tall glazing is recessed, under a continuous sign hood. The service bay on the right is separate.
 u=RDOOR if red else WDOOR;hi=SHOPW/2
 config = _shops['红旗连锁' if red else '舞东风']
 door = config['门框宽度']
 clear = config['通行宽度']
 a=u-door/2;b=u+door/2
 lightbox(red)
 box('ivory',0,.804,3.389,SHOPW,2.039,.224)
 box('cc',0,.727,4.585,SHOPW,1.934,.179)
 for s in [-1,1]:
  x=s*(hi-.232)
  with at(x,0):
   gridwall('dormst',0,0,.036,.472,4.499,1,6,.479,'dormline')
   box('dormst',0,.775,1.693,.459,1.6,3.367)
 box('shopdark' if red else 'paper',0,5.021,3.543,SHOPW,7.992,.189)
 lineslab(0,5.176,SUP,SHOPW,8.145,.878,.849,'shopfloor',th=.312)
 lineslab(0,.268,.168,SHOPW,1.822,.92,.671,'grano',th=.139)
 y=RECESS
 with at(0,y):
  # Shop window bays and continuous sill.
  strips=[(-hi+.196,-10.326),(-4.21,-3.32),(a-.914,a),(b,b+.259)]
  if not red:strips=[(-hi+.196,-10.326),(-5.796,-4.931),(a-.874,a),(b,b+.22)]
  for aa,bb in strips:
   gridwall('dormst',(aa+bb)/2,-.315,.107,bb-aa,GZ-.077,1,5,.919,'dormline')
  for aa,bb in [(strips[0][1],strips[1][0]),(strips[1][1],strips[2][0]),(strips[-1][1],hi-.29)]:
   m=(aa+bb)*.5;w=bb-aa
   h0=.913 if bb<a else .646
   box('dormst',m,.07,(h0+.116)/2,w,.227,h0-.116)
   box('porchfloor',m,-.065,h0,w+.025,.321,.093)
   glass_bay(m,.011,h0+.029,w,GZ-h0-.056,max(1,round(w/1.679)),'chrom','shopglass',1)
   if red and bb<=a:
    box('flagred',m,-.041,1.523,w,.021,.053)
    box('paper',m,-.041,1.563,w,.022,.026)
    box('flagblue',m,-.041,1.488,w,.023,.012)
  glass_port(u,.022,SUP,door,GZ-SUP-.043,clear,2.342,None,87,1,'shopglass','chrom',True)
  for s in [-1,1]:
   box('grano2',u+s*(door+clear)/4,.019,.523,(door-clear)/2,.207,.699)
   box('wusilver',u+s*(door+clear)/4,-.084,.853,(door-clear)/2,.116,.038)
  stone_steps(u,-.541,.167,clear+.164,.551,SUP-.167,2,'porchfloor',.892)
  box('sign',u,-.545,.231,.316,.024,.147)
  box('yellow',u,-.561,.231,.227,.008,.018)
  for xx in [-1.205,-.713,.82]:
   box('shopred',u+xx,.339,2.802,.313,.024,.19)
  box('marketlight',u,-.693,GZ-.114,door+.636,.136,.071)
  for xx in centers(-10.5,10.5,12):cyl('striplight',xx,-.371,3.231,.079,.054,n=8)
  if red:
   for h in range(5):
    box('crimson',u-1.345,-.548,.237+.042*h,.523,.368,.139)
    box('flagred',u-1.345,-.548,.296+.042*h,.55,.382,.026)
   box('seal',u+.888,-1.811,.321,.533,.43,.296)
   box('pale',u+.888,-1.811,.479,.571,.451,.055)
  for x in [-9.923,-5.379,-2.09,.993,3.245,6.131,9.063]:
   area_light(x,-.669,3.161,37,1.76,(.979,.987,1),label='商店檐下')
 if red:
  conditioner(2.942,.276)
  conditioner(-1.859,.276)
  # Broad display window with the two visible outdoor units.
 else:
  conditioner(-3.689,.261)
def roadfront(red):
 door=RDOOR if red else WDOOR
 depth=6.339 if red else 13.11
 curb=-depth
 box('dirt',0,-depth*.5,.077,SHOPW+.29,depth,.101)
 box('lawn2',0,(curb-.56)*.5,.121,SHOPW+.268,depth-.56,.027)
 for u in centers(-15,15,25):
  box('grano',u,curb,.099,1.192,.394,.178)
 box('lane',0,curb-.343,.045,30,.095,.014)
 if red:
  for a,b in [(-11.571,door-1.328),(door+1.318,11.536)]:
   hedge(a,-2.049,b,-2.049,.738,1.048,'hedge4',.154)
   for x in centers(a,b,max(2,round((b-a)/.35))):
    beam('bark',(x,-2.603,.168),(x+.028,-2.656,.962),.029)
    leafpack((x,-2.492,.932),(.368,.29,.259),2,rs.randrange(100000),147,.059)
    leafpack((x,-2.538,.618),(.364,.11,.414),2,rs.randrange(100000),105,.053)
  for i in range(162):
   xx=rs.uniform(-11.233,11.233)
   if abs(xx-door)<1.99:continue
   vy=rs.uniform(-5.516,-3.279)
   for v in range(34):
    phi=rs.uniform(-3.14,3.14);h=rs.uniform(.083,.325)
    tri('hedge4' if v%2 else 'leaf20',(xx-.047,vy,.124),(xx+.047,vy,.134),(xx+cos(phi)*.251,vy+sin(phi)*.249,.17+h))
  box('grano3',door,-3.346,.134,1.884,5.914,.052)
  for j in range(10):
   for i in [-1,1]:
    y=-.714-j*.576
    box('entrytile' if (j+i)%3 else 'grano',door+i*.454,y,.144,.897,.564,.063)
    box('stepLight',door+i*.454,y-.266,.178,.894,.025,.008)
  for j in range(3):box('entrytile',door+(j-1)*.622,-6.112,.172,.617,.413,.039)
  for s in (-1,1):
   box('grano3',door+s*.982,-3.244,.139,.119,5.663,.116)
  for xx,yy in [(-9.894,-4.963),(-3.268,-4.312),(3.345,-3.858),(9.542,-5.486)]:
   px,py,pz=coord(xx,yy,.148)
   tree(px,py,9.45 if xx>0 else 11.44,3.271,'香樟',pz,hero=True)
   for q in range(4):
    u,v,z=coord(xx+.874*cos(q*1.57),yy+.792*sin(q*1.57),.147)
    bush(u,v,.61,.617,'深绿',z)
 else:
  # The pale boulder, narrow rounded stone walk and shrubbery are all visible on the Wu Dong Feng photo.
  path=wupath()
  road=LineString(path)
  poly('grano3',road.buffer(1.049,cap_style='flat',join_style='round'),.16,.077)
  poly('dormdark',road.buffer(.964,cap_style='flat',join_style='round'),.174,.021)
  for k in range(22):
   p0=road.interpolate((k+.009)/22,normalized=True);p1=road.interpolate((k+.994)/22,normalized=True)
   ang=atan2(p1.y-p0.y,p1.x-p0.x)
   with at((p0.x+p1.x)/2,(p0.y+p1.y)/2,.137,degrees(ang)):
    for s in [-1,1]:
     box('greenpath' if k%4 else 'porchfloor',0,s*.464,0,p0.distance(p1),.916,.098)
    if k<15:
     for t in (-.273,-.136,0,.136,.273):
      cyl('bark4',t,-1.041,-.037,.065,rs.uniform(.121,.183),7)
  for a,b,v in [(-11.197,1.696,-3.121),(6.479,11.162,-3.225),(-10.732,-1.613,-6.098),(3.355,10.741,-9.452)]:
   hedge(a,v,b,v,.849,1.061,'hedge4',.166)
   for x in centers(a,b,max(2,round((b-a)/.397))):
    leafpack((x,v-.269,.978),(.409,.424,.246),2,rs.randrange(100000),187,.081)
    leafpack((x,v-.562,.678),(.398,.149,.361),2,rs.randrange(100000),127,.074)
  for xx,yy,h,r in [(-7.265,-7.678,11.446,3.831),(-1.929,-6.044,10.182,3.466),(3.231,-7.544,11.723,3.631),(8.994,-5.902,10.265,3.793),(9.616,-11.141,9.637,3.416),(-8.685,-11.726,9.88,3.719)]:
   px,py,pz=coord(xx,yy,.153)
   tree(px,py,h,r,'香樟',pz,hero=True)
  sphere('grano2',-3.154,-9.352,.339,.988,.819,.624,13,8,False,.26,rnd=rs)
  for u,v,q in [(-3.865,-9.113,.486),(-3.684,-9.728,.403),(-2.836,-9.651,.427)]:
   sphere('grano',u,v,.179,q,q*.799,q*.774,8,5,False,.32,rnd=rs)
  for j in range(76):
   u=rs.uniform(-10.439,10.464);v=rs.uniform(curb+1.03,-3.709)
   if road.distance(Point(u,v))<1.776 or hypot(u+3.172,v+9.308)<.93:continue
   px,py,pz=coord(u,v,.146)
   bush(px,py,rs.uniform(.48,.799),rs.uniform(.349,.884),rs.choice(['黄杨','深绿','绿篱']),pz)
  for u,v in [(-3.584,-10.158),(-2.697,-8.692),(-2.529,-10.881),(-.389,-6.009),(1.21,-10.192),(2.12,-7.642)]:
   for k in range(62):
    a=rs.random()*tau;d=rs.uniform(.115,.419);s=.036
    px=u+.053*cos(a);py=v+.053*sin(a)
    tri('leaf21',(px-s,py+.021,.153),(px+s,py-.021,.153),(px+d*cos(a),py+d*sin(a),.27+rs.random()*.25))
 for v in ([-2.461,-6.755] if red else [-2.635,-7.617,-11.03]):
  for u in (-5.251,1.385,7.124):area_light(u,v,4.119,(102 if red else 116),5.134,(.95,.986,1),(0,.086,-1),'商店树下补光')

def foodpack(x,y,z,w,h,typ,col,tag):
 # Package silhouettes are built from boxes, folded bags and bottles.
 with at(x,y,z):
  if typ==0:
   box(col,0,0,h/2,w,.141,h)
   box(tag,0,-.075,h*.607,w*.862,.011,h*.27)
   box('paper',-.122*w,-.078,h*.15,w*.48,.006,h*.065)
  elif typ==1:
   for s in [-1,1]:
    for j in [-1,1]:
     z0=h*(j+1)/2;z1=h*.512
     quad(col,(-w/2,0,z0),(w/2,0,z0),(w*.462,.076*s,z1),(-w*.462,.076*s,z1))
    tri(col,(w*.482*s,-.076,h*.512),(w*.482*s,.076,h*.512),(w*.5*s,0,h))
   box(col,0,0,.96*h,w*.99,.038,.073*h)
   quad(tag,(-w*.35,-.071,h*.571),(w*.29,-.071,h*.571),(w*.32,-.039,h*.791),(-w*.37,-.039,h*.791))
   quad('paper',(-w*.359,-.042,h*.246),(w*.332,-.042,h*.246),(w*.351,-.052,h*.305),(-w*.359,-.052,h*.305))
  elif typ==2:
   r=min(.052,.481*w)
   cyl(col,0,0,0,r,h*.71,7)
   cyl(col,0,0,h*.708,r,h*.178,7,.429*r)
   cyl(tag,0,0,h*.884,r*.465,h*.111,7)
   cyl(tag,0,0,h*.204,r+.002,h*.336,7)
   box('paper',0,-r-.001,.373*h,w*.382,.009,h*.096)
  else:
   cyl(col,0,0,0,w*.441,h,8,w*.505)
   cyl('paper',0,0,h*.962,w*.509,.015,8)
   box(tag,0,-w*.456,.44*h,w*.631,.012,h*.244)
def merchandise():
 for typ in range(6):
  g='商品柜'+str(typ)
  with mesh(g,asset=True):
   dark=typ in (0,1,2,5)
   cold=typ in (2,5)
   col='fridge' if dark else 'shelfsteel'
   h=2.042 if cold else 1.837
   w=1.186
   box(col,0,.177,h/2,w,.079,h)
   for side in [-1,1]:
    box(col,(w/2-.018)*side,.0,h/2,.036,.395,h)
   box('fridge',0,0,.079,w,.45,.153)
   for j in range(6):
    z=.164+j*(h-.17)/6
    box(col,0,0,z,w,.421,.033)
    box('regal' if typ==3 else 'marketcase',0,-.202,z+.006,w,.05,.049)
    for xx in centers(-w*.458,w*.458,6):
     box('shopcard' if (j+typ)%4==0 else 'wht',xx,-.229,z+.006,.109,.009,.038)
     box('grano3',xx,-.236,z+.006,.068,.006,.009)
    p=(2 if typ==2 or typ==5 and j>=3 else (0 if typ==5 else [0,1,2,0,1,3][(j*2+typ)%6]))
    n=10 if p==2 else 7 if p!=1 else 6
    for i,xx in enumerate(centers(-w/2+.039,w/2-.039,n)):
     if i%2==0:
      hp=rs.uniform(.67,.911)*(h-.17)/6
      m=package(rs.randrange(24)) if typ!=5 else rs.choice(['milkdoor','wusilver','wht','stock19','stock14','stock1'])
      if m=='milkdoor':m='ivory'
      tag=package(rs.randint(0,23)) if typ!=5 else rs.choice(['stock1','stock0','flagred','stock19','wugreen'])
     foodpack(xx,-.101+rs.uniform(-.019,.011),z+.024,1.011/n,hp,p,m,tag)
     if i%3:box(m,xx,.071,z+.021+hp*.472,.93/n,.123,.944*hp)
   box(col,0,0,h+.017,w,.419,.049)
   if cold:
    for x in [-w/2+.048,0,w/2-.048]:
     box('marketchrome',x,-.248,h/2,.052,.071,h-.041)
     box('striplight',x-.022,-.229,h/2,.012,.042,h-.259)
    for k in [-1,1]:
     panel('shopglass',k*w/4-w/4+.026,k*w/4+w/4-.026,-.259,.129,h-.04)
     cyl('fridge',k*.049,-.313,h*.369,.022,.432,n=7)
    box('marketcase',0,-.001,h+.169,w,.581,.291)
    box('marketlight',0,-.3,h+.19,w-.04,.036,.197)
    box('wugreen' if typ==5 else 'schoolblue',0,-.326,h+.19,w-.099,.016,.105)
    for v in [-.221,-.061,.072,.221]:box('wht',v,-.338,h+.181,.088,.01,.071)
def rack(n,x,y,ang,pattern,name,both=False):
 with at(x,y,SUP,ang):
  for j in range(n):
   u=(j-(n-1)/2)*1.193
   t=pattern[j%len(pattern)]
   put('商品柜'+str(t),u,-.224 if both else 0,0,0,name=name+'｜货架')
   if both:put('商品柜'+str(pattern[(j+1)%len(pattern)]),u,.224,0,180,name=name+'｜货架')
def stocks(name,x,y,ang,red):
 with at(x,y,0,ang):
  rack(9,-3.884,8.908,0,[2,5,2,5,5,2],name)
  rack(5,-10.783,5.294,90,[2,5,5,2] if red else [3,4,3],name)
  rack(5,10.767,5.504,-90,[2,2,5],name)
  rack(3,8.231,8.911,0,[0,3,2],name)
  rack(4,-5.487,1.838,0,[1,0,4] if red else [5,5,5],name,True)
  if red:
   rack(3,8.057,4.369,-90,[0,1,2,4],name,True)
   rack(2,3.335,7.492,0,[1,2],name,True)
   rack(3,2.771,4.044,90,[0,1,4],name)
   for j in range(5):
    rack(3,1.163-2.231*j,5.081,90,[0,1,4,3,1][j:]+[0],name,True)
   rack(1,1.102,2.987,180,[2],name)
  else:
   for j in range(4):
    rack(3,-7.931+j*2.611,5.31,90,[4,1,0,3],name,True)
   rack(3,1.013,1.827,0,[5],name,True)
   rack(3,1.02,4.411,90,[3,5,1],name)
   rack(4,7.583,5.121,-90,[0,1,3],name,True)
   rack(2,3.811,7.531,0,[0,1],name)
def counter(red):
 door=RDOOR if red else WDOOR
 with at(door-1.343,3.784,SUP,90):
  face='checkout' if red else 'wusilver'
  box(face,0,0,.454,3.983,.882,.909)
  box('tablewhite',0,0,.938,4.059,.93,.064)
  box('walnut' if red else 'wugreen',0,-.444,.166,4.01,.04,.121)
  box('flagred' if red else 'wugreen',0,-.476,.861,3.992,.051,.039)
  if red:
   for j in range(3):
    z=.247+j*.191
    box('fridge',0,-.458,z+.079,3.797,.025,.196)
    box('storeoak',0,-.522,z,3.905,.147,.033)
    for u in centers(-1.86,1.86,25):
     box(package(rs.randrange(0,24)),u,-.506,z+.087,.136,.103,.13)
     box('wht',u,-.557,z+.083,.103,.005,.031)
   # Countertop sweets and lollipops
   for k in [-.161,.198]:
    cyl('wht',k,-.173,.972,.132,.179,n=11)
    for i in range(26):
     t=i*2.399;d=rs.uniform(.098,.176)
     p=(k+d*cos(t),-.176+d*sin(t),1.192+rs.random()*.142)
     beam('pale',(k+.021*cos(t),-.183,.974),p,.007)
     sphere(package(rs.randrange(24)),*p,.038,.038,.039,n=6,l=4)
   for x in [1.396,1.695,-1.837]:
    box('oak',x,-.193,1.041,.273,.3,.14)
    for j in range(6):
     box(package(rs.randrange(24)),x+(j-2.5)*.04,-.244,1.113,.037,.128,.139)
  for k in [-1.141,.943]:
   with at(k,.036,.971):
    box('fridge',0,.087,.036,.344,.276,.063)
    box('marketcase',0,.107,.147,.084,.121,.227)
    box('sash',0,.132,.309,.498,.083,.336)
    box('shade',0,.19,.309,.466,.043,.314)
    box('marketcase',0,.046,.284,.31,.111,.212)
    box('marketchrome',.337,.049,.052,.153,.126,.1)
    box('sash',.338,.041,.139,.13,.096,.071)
    box('wugreen' if not red else 'shopred',.143,-.327,.041,.251,.184,.07)
    box('pale',.143,-.345,.093,.26,.198,.05)
    box('navy',.197,-.354,.119,.116,.091,.007)
    for i in range(3):
     for j in range(3):box('wugreen' if i==0 else 'acblade',.039+j*.025,-.398+i*.041,.123,.02,.022,.011)
  # Counter back wall faces down the entrance aisle.
  box('checkout' if red else 'paper',0,1.652,1.559,4.683,.21,3.112)
  for i in range(19):box('oak' if red else 'cc',-2.267+i*.251,1.536,1.534,.009,.023,3.068)
  if red:
   for j in range(3):
    x=.218+j*.833
    box('shopred' if j!=1 else 'flagblue',x,1.463,2.133,.814,.157,.297)
    box('shopcard',x,1.369,2.133,.481,.033,.052)
    for k in range(5):
     box('walnut',x,1.382,.768+k*.236,.819,.27,.027)
     for u in centers(-.343,.343,7):
      box(package(rs.randrange(24)),u+x,1.384,.882+k*.236,.086,.193,.153)
      box('wht',u+x,1.279,.925+k*.236,.066,.012,.039)
   text3('好好学习',-1.327,1.503,2.172,.261,'shopred','书',1.2,.015)
   text3('天天向上',-1.327,1.503,1.852,.261,'shopred','书',1.2,.015)
   box('shopred',-.792,1.502,1.407,.537,.091,.59)
   for i in range(6):box('softgold',-.792,1.447,1.596-i*.058,.326,.014,.009)
  else:
   box('wugreen',0,1.518,2.145,4.62,.083,.238)
   box('wured',0,1.511,2.35,4.62,.096,.095)
   for x in [-1.478,0,1.478]:
    box('wusilver',x,1.34,.624,1.449,.347,1.229)
    for s in (-1,1):
     box('marketchrome',x+s*.557,1.129,.693,.042,.061,.184)
     box('marketchrome',x+s*.631,1.147,.681,.009,.021,1.061)
def fruits(x,y):
 with at(x,y,SUP):
  box('marketcase',0,0,.343,3.615,.772,.652)
  for x in [-1.375,-.46,.46,1.375]:
   box('fridge',x,0,.674,.87,.747,.203)
   for j in range(4):
    for k in range(6):
     u=x-.331+.134*k;v=-.273+.18*j
     if x>1:
      path3('stock12',[(u,v-.108,.897),(u,v-.068,.815),(u,v+.041,.792),(u,v+.107,.863)],.045,n=6)
      box('seal',u,v-.099,.902,.031,.027,.036)
     else:
      m='stock21' if x>0 else 'stock15' if x<-.91 else 'stock2'
      sphere(m,u,v,.81+rs.uniform(-.043,.03),.081,.076,.084,8,5,jitter=.056)
   box('shopcard',x,.397,.771,.229,.054,.112)
def wucold():
 # The aisle is based on the in-store photograph reproduced in 2019.
 with at(-3.882,8.584,SUP):
  for j in range(9):
   u=(j-4)*1.193
   box('wusilver',u,-.059,2.197,1.194,.14,.291)
   box('wured',u,-.136,2.247,1.185,.027,.059)
   box('wugreen',u,-.137,2.128,1.185,.027,.043)
   if j%2==0:
    box('wht',u,-.162,2.204,.415,.028,.273)
    text3('舞东风',u,-.183,2.239,.096,'wured','黑',1.175,.011)
    box('wured',u,-.194,2.139,.158,.007,.017)
   for dx in (-.574,0,.574):
    box('marketchrome',u+dx,.023,1.026,.042,.108,1.983)
    box('striplight',u+dx,-.039,1.067,.018,.014,1.892)
   for dx in [-.114,.114]:
    cyl('silver',u+dx,-.126,.754,.024,.639,n=7)
    box('yellow',u+dx*2.51,-.039,1.891,.158,.009,.075)
  for xx in [-8.67,-5.44,-2.21]:
   cyl('shopred',xx,-.923,.007,.227,.006,n=21)
   marking('yellow',xx,-.923,.202,.013,.011,n=22)
   box('wht',xx,-.923,.014,.159,.039,.004)
  for y in [-.776,-2.761,-4.858]:
   box('silver',0,y,2.821,11.273,.109,.05)
   box('striplight',0,y,2.781,11.172,.052,.038)
  for x in points(-5.365,4.899,6):
   cyl('brass',x,-1.566,2.637,.008,.352,n=5)
   box('flagred',x,-1.566,2.707,.036,.164,.228)
   box('shopcard',x,-1.566,2.707,.041,.042,.064)
 for xx in points(-10.781,10.875,28):box('cc2',xx,5.287,3.436,.013,7.28,.038)
 for yy in points(1.814,8.791,11):box('cc2',.03,yy,3.435,21.891,.015,.041)
def shoproom(red):
 door=RDOOR if red else WDOOR
 box('ivory',0,9.324,1.836,SHOPW,.232,3.679)
 for s in (-1,1):
  box('dormst',s*11.113,5.198,1.836,.239,8.432,3.672)
  box('pale',s*10.513,5.114,3.361,1.124,8.21,.189)
 box('storeoak' if red else 'paper',0,8.846,2.976,22.18,.514,.915)
 for i in range(5):box('oak' if red else 'pale',0,8.571,2.656+.161*i,22.028,.021,.013)
 if not red:wucold()
 if red:
  box('pale',9.498,2.557,1.661,3.32,.189,3.414)
  box('grano2',7.766,1.84,1.836,.098,1.501,3.471)
  box('ivory',8.938,2.451,1.329,.912,.069,2.269)
  box('chrom',9.291,2.389,1.231,.17,.078,.054)
  for j in range(3):
   box('wugreen' if j==0 else 'schoolblue',9.951+j*.413,2.078,.661,.413,.597,.592)
  fruits(-1.129,2.072)
 for i,k in enumerate(['饮料','牛奶','面包','文具','零食','饮料','果汁']):
  x=-9.26+i*3.128
  box('mahogany' if red else 'wugreen',x,8.514,2.923,1.824,.153,.492)
  text3(k,x,8.429,2.924,.228,'shopcard' if red else 'paper','黑',1.279,.013)
 # White rim with inset spots around the dark open ceiling.
 for y in [1.59,8.314]:
  box('wht',0,y,3.361,22.191,.963,.174)
  for x in points(-10.24,10.24,21):
   cyl('marketlight',x,y,3.238,.064,.044,9)
 for x in [-9.131,-6.803,-4.608,-2.359,-.011,2.168,door,8.979]:
  if red:
   box('shade',x,5.009,3.388,.046,5.954,.089)
   for t in [2.191,3.419,4.546,5.884,6.96,7.927]:
    cyl('sash',x,t,3.132,.057,.24,n=9)
    cyl('marketlight',x,t,3.118,.052,.038,n=10)
  else:
   for t in [2.776,4.432,6.083,7.716]:
    box('silver',x,t,3.336,.236,1.413,.077)
    for sx in [-.069,.069]:box('marketlight',x+sx,t,3.283,.059,1.334,.049)
  for t in [2.478,5.044,7.641]:
   area_light(x,t,3.095,72 if red else 83,2.396,(1,.881,.773) if red else (.913,.981,1),label='超市筒灯' if red else '日光灯')
 if red:
  for u in [-6.982,-.361,7.039]:
   box('pale',u,5.143,3.369,1.013,1.005,.166)
   for i in range(8):box('marketcase',u,4.832+.088*i,3.273,.768,.031,.026)
 counter(red)
def shops():
 group('11 生活区·学生宿舍')
 merchandise()
 for red in (True,False):
  name,x,y,ang=('红旗连锁',XWEST,REDFACE,-90) if red else ('舞东风',XEAST,WUFACE,90)
  with mesh(name+'｜招牌、橱窗、门扇与踏步',x,y,0,ang):front(red)
  with mesh(name+'｜店外树篱、石板路与种植池'):
   with at(x,y,0,ang):roadfront(red)
  with mesh(name+'｜收银台、货柜、灯轨与室内',x,y,0,ang):shoproom(red)
  stocks(name,x,y,ang,red)
  with at(x,y,0,ang):
   def view(label,a,b,lens):cam(label,coord(*a),coord(*b),lens)
   if red:
    view('78 红旗连锁',(5.031,-10.564,1.741),(1.533,.485,2.685),23.991)
    view('79 红旗连锁收银台',(6.603,6.619,1.99),(5.572,1.387,1.969),21.724)
    view('94 红旗连锁店前小路',(6.362,-8.335,1.577),(3.702,.009,2.371),22.851)
    view('95 红旗连锁货架',(.084,7.916,1.893),(-.287,1.213,1.636),22.6)
   else:
    view('80 舞东风',(-1.356,-16.498,1.672),(-.294,.112,2.443),26.709)
    view('89 舞东风冷柜',(-.846,7.473,1.891),(-8.135,7.702,1.909),23.511)
    view('99 舞东风店内',(4.889,6.866,1.959),(3.794,1.328,1.773),20.501)
    view('96 舞东风石板路',(-2.344,-13.909,1.659),(-.842,-.843,2.107),31.233)
