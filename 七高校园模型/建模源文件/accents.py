"""Climbers on masonry and pergolas. Entrance planting and walking scale details."""
from bays import *
from flora import leafpack,hedge,bush,tree,planter
from central import X0
from random import Random
R=Random(8305)
def strand(k,low):
 name='络石藤·%d'%k+('·简' if low else '·叶')
 if name in meshes:return name
 with mesh(name,asset=True):
  rg=Random(3487+k*431);h=10
  for j in range(3):
   u=(j-1)*.37
   spine=[(u,-.015,0)]
   end=h*rg.uniform(.847,1.)
   for i,t in enumerate(points(.026,1,50)):
    u=max(-.96,min(.96,u+rg.uniform(-.24,.24)))
    p=(u,-.045-.04*rg.random(),t*end)
    rod('bark3',spine[-1],p,.019*(1-.7*t),n=4,cap=False);spine.append(p)
    # offsets fan out to make a ragged boundary
    s=(-1 if i%2 else 1)
    reach=rg.uniform(.14,.58)
    l=(u+reach*s,p[1]-.018,t*end+rg.uniform(-.34,.13))
    if not low:rod('bark',p,l,.0095,.002,n=4,cap=False)
    if low:
     for a,b in [(l[0],l[2]),(p[0],p[2])]:
      f=rg.uniform(.15,.324);hh=rg.uniform(.146,.33);d=rg.uniform(-.17,-.07)
      quad('leaf%d%d'%((k%3),rg.randrange(1,4)),(a-f,d,b),(a,d+.09,b-hh),(a+f,d,b+.02),(a+.04,d-.12,b+hh))
    else:
     leafpack(mix3(p,l,.63),(.34,.074,.19),k%3,10450*j+i+37*k,22,.122)
 return name
def ivy(x,y,z,w,h,a=0,thin=0):
 with at(x,y,z,a):
  n=max(1,round(w/(1.32+thin)))
  for j,u in enumerate(centers(-w/2,w/2,n)):
   k=R.randrange(6)
   ht=R.uniform(.73,1.044)*h if j!=n//2 else h
   sc=(R.uniform(.73,1.14),1,ht/10)
   for low in [True,False]:
    put(strand(k,low),u,.015,0,0,sc,lod='web' if low else 'blender',name='立面爬藤')
def climbers():
 group('23 墙面爬藤与修剪树')
 for x in [-249.49,-151.28]:
  ivy(x,75.19,.28,8.62,21.95,180)
 ivy(-253.94,64.74,1.98,21,19.31,-90,2)
 ivy(-142.35,61.92,.46,12.8,21.9,90)
 ivy(-144.01,74.25,.24,5.61,21.44,180)
 ivy(-152.01,44.32,.23,3.43,19.3,90)
 for x in [-234.46,-198.63,-159.18]:ivy(x,75.49,.28,2.51,15.41,180)
 ivy(-221.1,18.34,.054,3.21,20)
 ivy(-214.4,18.31,.3,1.67,9.4)
 ivy(-205.25,18.57,2.45,1.41,5.34)
 ivy(-143.79,18.37,.22,2.42,17.4)
 ivy(-61.92,-42.22,.11,9.33,12.8,90,1)
 ivy(-88.15,-35.25,.096,51.31,12.42,180,3.83)
 ivy(-117.23,-62.4,8.488,12.36,5.281,-90,2)
 for x,y,w in [(-181.25,110.27,12.4),(-250.9,169.36,10.84)]:
  ivy(x,y,.38,w,18.42,-90,2.1)
 for x,y in [(-124.19,153.98),(-124.19,110.99)]:ivy(x,y,.47,12,18.24,90,2.23)
 ivy(-271.55,187.73,.52,14,19.85,90,2.6)
 ivy(-271.58,148.21,.49,13.5,21.7,90,1.7)
 ivy(-78.29,79.32,.15,6.1,12.89)
 ivy(-56.47,79.29,.15,4.52,12.69)
 ivy(-94.73,120.44,4.82,5.51,6.18,-90,1.19)
 ivy(-279.99,116.49,.31,4.62,13.26,90)
 for a,b in [(-248.06,9.14),(-243.31,9.1),(-237.69,9.16),(-225.94,9.08)]:
  ivy(a,b-.49,.18,.96,4.88,0)
 for u in range(8):ivy(-242.61+u*2.17,12.87,2.11,1,3.12,180)
 # Glazed corner and foliage across two stair screens
 for x,y,a in [(-283.79,-70.01,90),(-338.41,-61.2,-90),(-338.52,4.6,-90),(-221.03,-34.6,90),(-144.3,10.7,90)]:
  ivy(x,y,.139,4.1,17.41 if x<-200 else 7.78,a,1.63)
 for j in range(4):
  with mesh('云片迎客松·%d'%j,asset=True):
   p=(.0,0,0)
   for k in range(6):
    t=k/5
    q=(.25*sin(6*t),.173*cos(8*t),.8+t*3.7)
    rod('bark3',p,q,.183-.12*t,.15-.125*t,n=9)
    r=1.18-.5*t
    x=q[0]+(-1)**k*(.63-.58*t);y=q[1]+.36*cos(9*t+j);z=q[2]+.24
    rod('bark2',q,(x,y,z),.093-.037*t,.014,n=6)
    sphere('leaf21',x,y,z,r,.873*r,.48*r,9,5,True,.11)
    leafpack((x,y,z),(r,r*.89,.44*r),2,k+53*j,520,.089)
    p=q
 for s in [-1,1]:
  for j,(dx,y,h) in enumerate([(11.64,7.51,.932),(14.31,12.1,1.11),(17.1,14.81,1.13),(21.51,9.34,1.02)]):
   put('云片迎客松·%d'%j,X0+dx*s,y,.17,52*j+90*s,h)
 put('云片迎客松·1',-214.08,15.92,.15,15,.762)
def entrances():
 group('19 座椅、景石与照明')
 with mesh('图书馆｜石材引道、题字石与扶手',-209.6,17.91):
  box('pathstone',0,-5.38,.146,6.62,10.4,.092)
  for s in [-1,1]:
   rail((s*3.18,-5.12,.192),(s*3.18,-.677,.192),.84,1.12,'silver',.051,0,pickets=True)
   hedge(3.84*s,-5.8,3.84*s,-1.64,.83,.94,'hedge',.17)
  for v in [-6,-7.2,-8.4,-9.6]:
   box('grano3',0,v,.192,6.39,.021,.01)
  box('pathstone',0,-8.96,.129,6.81,3.72,.13)
  with at(-4.21,-4.46,.21,15):
   sphere('rock2',0,0,.62,1.21,.614,.94,10,6,False,.12)
   profile('rock2',[(-.76,.33),(.8,.41),(.86,.91),(.42,1.24),(-.63,1.2),(-.83,.87)],-.605,.38)
   for j,pair in enumerate(['酌古','準今','闡揚','學界']):
    text3(pair,.504-j*.336,-.625,.855,.238,'teal','楷',1.31,.019,vertical=True)
  area_light(.018,-4.09,5.34,410,5,(1,.94,.84),label='图书馆门厅反射')
 for u in [-217.6,-213.5,-204.1]:
  bush(u,10.42,1.13,.99,'杜鹃',.193)
def accents():
 climbers();entrances()
