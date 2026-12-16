"""盛安街南门、校名石、红砖树阵和中轴广场。"""
from bays import *
from flora import tree,bush,planter,hedge,cycad
from central import X0
def gatehouse(w=11.65,d=8.3):
 base('red',0,0,0,w,d,4.24)
 for a in [0,90,180,270]:
  b= w if a%180==0 else d
  dist=(d if a%180==0 else w)/2
  with at(0,0,0,a),at(0,-dist):
   ww=b*.33
   curve=[(x,2.92+.56*(1-(x/ww)**2)) for x in points(-ww,ww,24)]
   profile('red2',[(-ww,.43),(ww,.43)]+list(reversed(curve)),-.033,.078)
   profile('glass',[(-ww+.17,.58),(ww-.17,.58)]+[(x*.97,z-.135)for x,z in curve[::-1]],-.055,.021)
   for u in points(-ww+.18,ww-.18,10):
    top=2.85+.53*(1-(u/ww)**2)
    box('frame',u,-.085,(top+.57)/2,.055,.07,top-.57)
   box('frame',0,-.082,2.67,ww*2-.27,.08,.092)
   box('cc',0,-.102,.524,ww*2+.16,.32,.155)
   for s in [-1,1]:
    base('red',s*(ww+.34),-.099,0,.72,.28,4.23)
    base('deep',s*(ww+.8),-.02,.55,.07,.06,2.34)
   box('red3',0,-.08,3.81,b,.23,.37)
   curtain(0,.205,4.29,b-.81,1.24,round(b/1.33),1,'frame','glass1')
   for s in [-1,1]:base('ivory',s*(b*.5-.38),.19,4.21,.49,.54,1.35)
 box('grano2',0,0,4.22,w+.31,d+.31,.22)
 hip(0,0,w+2,d+1.95,5.86,1.25,'tile')
 box('cc',0,0,5.49,w+1.58,d+1.59,.14)
def schoolstone():
 # horizontally banded stone plinth, cut gold type and natural outcropping
 with at(X0,-93.1):
  poly('lawn2',sh.affinity.scale(Point(0,0).buffer(1),10.1,4.56),.162,.23,'grano')
  base('rock3',0,0,.16,14.52,1.24,2.28)
  for j in range(30):
   box(['granodk','wet','granodk','basalt','wet'][j%5],0,-.657,.219+j*.074,14.74,.122,.071)
  box('grano3',0,-.04,2.43,14.99,1.43,.1)
  text3('成都七中',.36,-.735,1.663,1.11,'gold','书',pitch=1.37,d=.096)
  text3('High School No.7 Chengdu',1.08,-.737,.751,.412,'gold2','英',pitch=.7,d=.036,stretch=.77)
  box('brass',.96,-.751,.99,.044,.027,.04)
  for s in [-1,1]:
   for i in range(5):
    with at(s*(3.43+.68*i),-.86,0,18*s):
     sphere(['rock2','cc2','rock'][i%3],0,0,.18,.85,.58,.34+i*.245,n=8,l=5,sm=False,jitter=.24)
   cycad(5.83*s,-1.44,.14,1.24,s*5+11)
   cycad(7.25*s,-.33,.17,.88,s*15+31)
  hedge(-7.14,1.21,7.14,1.21,2.42,1.46)
  for j in range(12):
   t=j/12*pi
   bush(X0+8.9*cos(t),-93.1+3.27*sin(t),1.29,1.67,'绿篱',.16)
  bush(X0,-96.4,1.27,.325,'红檵木',.15)
  for i in range(40):
   t=i/40*tau
   sphere(['pink4','pink3','flower'][i%3],1.55*cos(t),-3.27+.57*sin(t),.264,.183,.173,.126,n=6,l=4,jitter=.09)
def gate():
 group('06 南门与中轴广场')
 with mesh('盛安街｜南门双亭'):
  for s in [-1,1]:
   with at(X0+s*20.2,-93.34):
    gatehouse()
    with at(-s*5.1,-4.34):
     box('sign',0,-.06,2,.86,.09,3.83)
     text3('成都七中',0,-.126,2.05,.62,'gold2','书',pitch=1.27,d=.025,vertical=True)
    with at(-s*6.02,-2.5):
     cyl('grano',0,0,0,.18,2.43)
     sphere('lamp',0,0,2.67,.25)
   for j in range(11):
    box('chrom',X0+s*(13.98-j*.132),-94.86,1.09,.068,.86,1.95)
   box('silver',X0+s*13.31,-94.86,2.05,1.51,.9,.072)
 with mesh('校名石｜横纹芝麻黑石材与苏铁'):schoolstone()
 with mesh('广场｜砖铺地与石材分格'):
  slab('plaza',-221,-103,-145.1,4.73,.034)
  slab('plaza',-212,-104.65,-154.3,-84,.05)
  for u in range(-6,7):
   box('ivorypath',X0+6*u,-49.06,.052,.385,107.35,.039)
  for v in range(18):
   box('ivorypath',X0,-98.84+6*v,.058,75.4,.406,.035)
  # landings and shallow apron below the main staircase
  wall('grano2',-202,2.50,.028,-163.22,15.9,.085)
  for i in range(-11,12):box('stepDark',X0+1.68*i,8.31,.086,.016,10.9,.002)
  for y in points(3.05,13.8,11):box('stepDark',X0,y,.086,38.65,.014,.003)
  for j in range(3):box('step',X0,2.06+j*.16,.035+j*.018,38.77,.18,.055)
  for s in [-1,1]:
   wall('lawn',X0+s*12.19,5.2,.05,X0+s*35.86,17.78,.178)
   hedge(X0+s*13,5.6,X0+s*35.55,5.6,.62,.87,'hedge2',.14)
   hedge(X0+s*13,5.71,X0+s*13,16.67,.75,1.14,'hedge',.16)
   for j in [0,1,2,3]:
    x=X0+s*(14.1+j*5.67)
    if s<0 and j==2:x+=3.2
    bush(x,7.13,1.06,1.66,['绿篱','深绿','黄杨','深绿'][j],.17)
    if j in (0,2):tree(x+(s*1.5 if s>0 or j==0 else 4.8),10.12,8.5-j*.6,2.22,'香樟',.17,hero=True)
   tree(X0+s*33,9.94,11.7,3.76,'乔木',.17,hero=True)
  wall('lawn2',X0-12.2,-81.8,.05,X0+12.2,-28.25,.158)
  for i in [-1,1]:
   box('grano',X0+i*12.22,-55,.153,.247,53.85,.129)
   box('grano',X0,-55.035+26.78*i,.153,24.8,.236,.129)
  for s in [-1,1]:
   for j,y in enumerate(points(-78.72,-24.68,10)):
    for n in [0,1]:
     x=X0+s*(15+6*n)
     planter(x,y,2.65,.4,z=.076)
     r=2.55 if n==0 else 2.9
     tree(x,y,12.02+5.32*rng.random()+n*.7,r+.88*rng.random(),('窄冠' if n==0 else '香樟'),.49,support=not n,hero=True)
   for x in [9,15,21,27]:
    planter(X0+x*s,-20.9,2.5,.37,z=.076)
    tree(X0+x*s,-20.9,10.38+1.8*rng.random(),2.64,'窄冠',.47,support=True,hero=True)
   for x in [15,21,27]:
    planter(X0+x*s,-9.04,2.51,.37,z=.075)
    tree(X0+x*s,-9.04,10.8+2.73*rng.random(),2.71,'银杏',.46,True,True)
   for i in range(6):
    bush(X0+s*(10.84+.25*i),-76.26+8.4*i,1.08,.83+.72*rng.random(),['绿篱','红檵木','黄杨'][i%3],.17)
   for u in range(5):
    bush(X0+s*(9.54-u*.84),-78.83+.32*u,.52,.61,'杜鹃',.18)
   for k in range(3):
    x=X0+s*(28.33+3.67*k)
    wall('lawn',x-2.11,-84,.069,x+2.12,-23.2,.12)
    for j in range(7):
     y=-79+j*8.12+rng.uniform(-1.63,1.42)
     if s<0 or y< -70 or y> -47:tree(x,y,rng.uniform(9,14),rng.uniform(2.77,4.21),'香樟',.12)
 cam('05 盛安街南门',(X0+.6,-108.4,2.55),(X0,-89.24,3.44),30.5)
 cam('06 穿过树阵',(X0-17.95,-76.3,1.68),(X0-17.95,-36.74,3.47),33)
def connector():
 group('06 南门与中轴广场')
 with mesh('七里香长廊｜方柱与混凝土格栅'):
  for x,y,length,angle in [(-239.4,11.1,27,0),(-251.0,24.5,23,90)]:
   with at(x,y,0,angle):
    base('grano',0,0,.02,length+1.02,5.13,.13)
    for s in (-1,1):
     box('ivory',0,s*2.07,4.36,length+.6,.34,.51)
     for u in points(-length/2,length/2,round(length/5.7)+1):
      base('red',u,s*2,0,.61,.65,4.24)
      box('grano3',u,2*s,.23,.73,.76,.24)
    for u in points(-length/2,length/2,round(length/.77)+1):
     box('ivory',u,0,4.83,.206,5.09,.49)
    for x0 in points(-length/2,length/2,round(length/6)+1):
     rod('bark',(x0,-1.63,.16),(x0+.32,-1.7,4.8),.068,n=6)
     for i in range(6):
      sphere('hedge' if i%2 else 'hedge2',x0+1.26*cos(i*2.36),-1.39+sin(2*i)*1.06,5.21,.94,.78,.43,n=7,l=4,jitter=.26)
 with mesh('通往艺术楼的双层连廊',-145.75,8.96,0,90):
  for x in points(-38,38,13):
   for s in [-1,1]:
    base('red',x,2.2*s,0,.69,.71,8.56)
    box('grano',x,2.2*s,.18,.78,.82,.35)
   box('cc',x,0,4.04,.55,4.82,.56)
   box('cc',x,0,8.03,.55,4.82,.52)
  box('grano',0,0,.081,76.4,5,.158)
  box('ivory',0,0,4.22,76.4,4.9,.35)
  box('ivory',0,0,8.27,76.4,5.12,.39)
  for s in [-1,1]:
   rail((-38,2.31*s,4.36),(38,2.31*s,4.36),1.1,nbar=3,pickets=True)
   for i in range(38):
    u=-38+i*2
    quad('skylight',(u,0,9.02),(u+2,0,9.02),(u+2,s*2.5,8.47),(u,s*2.5,8.47))
    beam('ironLight',(u,0,9.06),(u,s*2.5,8.52),.108)
 with mesh('体育场侧小楼与露台',-132.38,41.63):
  base('red',0,0,.04,19.87,23.45,7.73)
  for a in (0,90,180,270):
   d=12.16 if a%180==0 else 10.28
   length=20.5 if a%180==0 else 24.4
   with at(0,0,0,a):
    facade(0,-d,0,length,0,4,2,3.91,'ribbon')
    box('pale',0,-d,7.88,length+.29,.34,.52)
  box('grano2',0,0,7.76,20.82,24.36,.2)
  for y in (-9.83,9.83):
   box('skylight',0,y,8.04,20.61,4.18,.14)
   for x in points(-10.1,10.1,12):box('ironLight',x,y,8.12,.059,4.18,.09)
