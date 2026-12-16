"""书院楼梯。梯段为闭合的锯齿剖面，踏步、扶手、分色带和平台共用同一组标高。"""
from bays import *

# Origin on the courtyard side, centred on the two flights.
W=4.80
XHALF=W/2
GAP=.195
FW=(W-GAP)/2
CENTRE=(FW+GAP)*.5
Y0=2.86
RUN=4.34
Y1=Y0+RUN
Y2=10.53
N=13
LAND=.34
CX=3.06
material('stairgranite','A39E96',.45,0,'stone')
material('stairguard','353E40',.37,.48)
material('stairporcelain','E3E0D7',.23,.08)
material('stairwall','FAF3E3',.82,0,'stucco')
material('stairwood','975324',.41,0,'wood')
material('stairedge','534D47',.56)
material('stairy','FFC61A',.56,0)
material('stairjoint','BEB7AD',.64)
def flooring(x,y,z,w,d):
 box('stairgranite',x,y,z-.024,w,d,.048)
 for u in points(-w*.5,w*.5,round(w/.74)+1)[1:-1]:
  box('stairjoint',x+u,y,z+.0008,.009,d,.0016)
 for v in points(-d*.5,d*.5,round(d/.74)+1)[1:-1]:
  box('stairjoint',x,y+v,z+.001,w,.008,.002)
def flight(z,half,side):
 # One single extruded section, oriented along the +Y axis.
 dy=RUN/N;dz=half/N
 with at(side*CENTRE,Y0 if side<0 else Y1,z,0 if side<0 else 180):
  outline=[(0,-.216)]
  for k in range(N):
   j=(k+1)*dz
   outline.extend([(k*dy,j),((k+1)*dy,j)])
  outline.append((RUN,half-.204))
  with at(0,0,0,90):profile('stairgranite',outline,-FW*.5,FW)
  for k in range(N):
   y=k*dy;zi=(k+1)*dz
   # Yellow stripes are continuous on the vertical risers and horizontal treads.
   box('stairy',0,y+dy/2,zi+.00145,.095,dy,.0029)
   box('stairy',0,y-.00145,zi-dz/2,.095,.0029,dz)
   for sx in (-1,1):
    for v in (.035,.057):
     box('stairedge',sx*(FW+.103)*.25,y+v,zi+.001,(FW-.12)*.5,.007,.002)
  edge=FW*.5-.068
  # Handrail endpoints meet over the same landing. Post feet stay within the treads.
  for k in [0,3,6,9,12]:
   u=(k+.5)*dy
   z0=(k+1)*dz
   box('stairguard',edge,u,z0+.442,.046,.042,.918)
   box('stairguard',edge,u,z0+.054,.068,.064,.113)
  for j in (.245,.416,.587,.758,.94):
   top=j>.9
   beam('stairwood' if top else 'stairguard',(edge,0,j+dz/2),(edge,RUN,j+half+dz/2),.085 if top else .023,.062 if top else .021)
def endrail(y,z,half):
 for a in (-1,1):
  box('stairguard',a*(GAP/2+.068),y,z+.48,.043,.043,.992)
 for h in (.245,.416,.587,.758,.94):
  top=h>.9
  beam('stairwood' if top else 'stairguard',(-GAP/2-.068,y,z+h+half/(2*N)),(GAP/2+.068,y,z+h+half/(2*N)),.085 if top else .021,.062 if top else .022)
def trim(x,y,z,ang,L,h,sl=0):
 with at(x,y,z,ang):
  for mat,a,b,yy in [('stairedge',-.07,.198,.0),('stairporcelain',.198,1.145,.006),('grano3',1.145,1.209,-.005)]:
   profile(mat,[(0,a),(L,sl+a),(L,sl+b),(0,b)],-.028+yy,.036)
  for u in points(0,L,max(2,round(L/.68)+1))[1:-1]:
   box('stairjoint',u,-.024,.64+sl*u/L,.008,.006,1.0)
def stair_core(name,b,y0,hh,index):
 a=b-CX
 with mesh(name+'｜梯间·双跑梯段和水平平台',a,y0,LAND):
  for lv in range(5):
   z=lv*hh
   flooring(0,Y0*.5,z,W,Y0)
   if lv==4:break
   zm=z+hh/2
   base('cc',0,(Y1+Y2)/2,zm-.228,W,Y2-Y1,.18)
   flooring(0,(Y1+Y2)/2,zm,W,Y2-Y1)
   # Small directional arrows on the level turn, independent of the contrasting tread strips.
   for side in (-1,1):
    with at(side*.973,Y1+1.429,zm+.005):
     slab('stairy',-.258,-.069,.128,.069,0)
     tri('stairy',(.122,-.151,0),(.373,0,0),(.122,.151,0))
   flight(z,hh/2,-1);flight(zm,hh/2,1)
   endrail(Y1,zm,hh/2)
   if lv>0:endrail(Y0,z,hh/2)
   # handrail at the window: straight across, then round the corner
   for p,q in [((-2.33,Y2-.22,zm),(2.18,Y2-.22,zm)),((2.18,Y2-.22,zm),(2.18,Y1+.12,zm))]:
    rail(p,q,1.12,1.04,'stairguard',.045,5,cap=.048)
    beam('stairwood',off(p,(0,0,1.16)),off(q,(0,0,1.16)),.092,.064)
   # The outer legs of the trim align with the slopes on the respective sides.
   trim(-XHALF,Y0,z,90,RUN,hh,hh/2)
   trim(XHALF,Y1,zm,-90,RUN,hh,hh/2)
   trim(-XHALF,Y1,zm,90,Y2-Y1,hh)
  rail((-XHALF,Y0-.069,4*hh),(.10,Y0-.069,4*hh),1.08,.89,'stairguard',.046,4)
  beam('stairwood',(-XHALF,Y0-.069,4*hh+1.106),(.1,Y0-.069,4*hh+1.106),.078,.052)
  # Short, level returns terminate the handrail at the first and last storeys.
  for x,z in [(-GAP*.5-.068,0),(GAP*.5+.068,4*hh)]:
   base('stairguard',x,Y0-.12,z,.042,.042,1.026)
   box('stairwood',x,Y0-.06,z+.94+hh/(4*N),.082,.134,.062)
 with mesh(name+'｜梯间·转角外窗与白瓷墙裙',a,y0,LAND):
  # Side wall directly adjacent to the teaching rooms, with real full-height entry gaps.
  base('stairwall',-XHALF-.108,(Y2+Y0)/2,0,.213,Y2-Y0,hh*5-.035)
  base('stairwall',XHALF+.067,3.641,0,.128,7.28,hh*5-.027)
  # North/eastern glazing is framed around each half landing instead of crossing it.
  for lv in range(5):
   z=lv*hh
   base('stairwall',-XHALF-.104,.28,z,.202,.56,hh)
   base('stairwall',-XHALF-.104,2.666,z,.202,.388,hh)
   box('stairwall',-XHALF-.104,1.51,z+hh/2+1.393,.202,1.92,hh-2.786)
   for v in (.555,2.46):
    box('beech',-XHALF-.111,v,z+1.402,.26,.096,2.84)
   box('beech',-XHALF-.109,1.513,z+2.775,.26,1.98,.1)
   box('charcoal',-XHALF-.117,1.513,z+.003,.245,1.855,.006)
   for j in range(9):
    p=.661+.196*j
    quad('stairy',(-XHALF-.232,p-.062,z+.007),(-XHALF,p+.046,z+.007),(-XHALF,p+.142,z+.007),(-XHALF-.232,p+.034,z+.007))
   # Tall recess open to the bridge. Leave the central portion open.
   for t in [-1,1]:
    base('stairwall',t*1.913,.27,z,.966,.172,hh-.05)
   box('stairwall',0,.27,z+hh-.664,2.87,.172,1.232)
   trim(XHALF,Y0,z,-90,Y0-.22,hh)
   # Landing light and wayfinding disk
   with at(XHALF-.074,1.44,z+1.976,90):
    with at(0,0,0,180):
     box('stairguard',0,0,0,.61,.05,.42)
     text3(str(lv+1)+'F',0,-.029,0,.24,'ivory','英',.93,.012)
   box('stairguard',XHALF-.052,1.42,z+.508,.031,.594,.197)
   box('teal',XHALF-.082,1.42,z+.508,.035,.524,.154)
   with at(XHALF-.102,1.42,z+.508,-90):
    profile('striplight',[(-.18,0),(-.08,-.057),(-.08,-.018),(.15,-.018),(.15,.018),(-.08,.018),(-.08,.057)],-.003,.004)
   box('striplight',0,1.46,z+hh-.314,1.174,.175,.062)
   area_light(-.04,1.54,z+hh-.405,111,1.96,label='楼梯平台')
   with at(0,Y2+.063,z):
    curtain(0,0,.055,W,hh-.085,4,2,'stairguard','milky',th=.081)
    box('stairguard',0,0,.036,W,.178,.113)
    box('stairguard',0,.11,hh*.5,W,.174,.088)
   with at(XHALF+.047,(Y2+Y1)/2,z,90):
    curtain(0,0,.055,Y2-Y1,hh-.085,3,2,'stairguard','milky',th=.08)
    box('stairguard',0,0,.036,Y2-Y1,.165,.113)
   if lv<4:
    area_light(0,9.96,z+3.62,219,2.7,(.87,.959,1),(0,-1,-.47),'楼梯窗反射')
    box('striplight',0,8.66,z+hh*1.5-.27,1.1,.213,.051)
 # Cameras must be expressed in the outer academy transform.
 def stat(label,eye,aim,lens):
  def xyz(p):return coord(a+p[0],y0+p[1],LAND+p[2])
  cam(label,xyz(eye),xyz(aim),lens)
 if index==1:
  stat('81 芙蓉书院折返梯',(.943,1.064,hh*2+1.622),(.025,7.601,hh*2-.634),20.3)
  stat('82 玻璃转角平台',(-1.31,9.52,hh*1.5+1.64),(-.12,2.82,hh*1.5+1.33),20)
 if index==2:stat('83 墨池书院上楼',(-1.44,1.18,hh+1.578),(-.91,6.92,hh+2.39),21)
 if index==3:stat('84 子云书院梯口',(-5.294,1.467,hh*3+1.64),(-1.221,2.02,hh*3+1.51),23)
