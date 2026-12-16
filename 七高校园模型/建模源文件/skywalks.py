"""Three academies. Public galleries, their landings, and a furnished fourth-storey terrace.
The covered decks and the terrace share a single footprint. No full-width rail crosses an entry.
Source references are listed in the notes supplied with the model.
"""
from roomkit import *
H=4.17
LEVELS=(1,2,3)  # local elevation offsets, 1=2F
TERRACE=3
WEST,EAST=-289.72,-284.37
FR=-15.22
MO=-38.43
ZN,ZS=-15.93,-20.19
ZE=-272.27
MOW,MOE=-293.045,-289.22
MO_LANDING=-32.48
FLOOR=.34
fill("""
porcelainG BDB8AC .35 .07 stone
terraceG D5C8B4 .64 .0 paver
groutG 867B6E .5 .0
ironG 464F52 .38 .39
stuccoG F0EADC .67 .0 stucco
tileG BBAFA2 .43 .07 stone
paperG E0D8CC .66 .0
softG F8EFE2 .77 .0
seatG 4B3931 .56 .15 wood
powderG C5CDCB .36 .31
topG 719448 .95 .0 turf
""")
def link_offsets(index,j):
 if index==3 and j in LEVELS:
  return [(-25.51-ZN-.02,-25.51-ZS+.02)]
 return []
def exterior(w,c,s,H,index,west=None):
 # Recessed clear windows. No opaque backing between the room and the garden.
 def module(a):
  mat='red2' if index==2 else 'red'
  h=.897;top=3.562
  for x in [-a/2+.238,a/2-.238]:
   base(mat,x,.192,0,.476,.384,H)
  box(mat,0,.184,h/2,a-.94,.365,h)
  box(mat,0,.182,(H+top)*.5,a-.94,.365,H-top)
  for i,u in enumerate(centers(-a/2+.416,a/2-.416,3)):
   dim=(a-.832)/3
   window(u,.167,h,dim-.215,top-h,3,'frame','roompane',.214,True,.052,.055,False,True)
   if i!=2:box('grano2',u+dim/2,.202,(top+h)/2,.218,.383,top-h)
  box('deep',-a/2+.159,-.017,H/2,.063,.049,H-.63)
  box('ivory',0,.062,H-.113,a,.235,.135)
 if west is not None:
  t,j=west
  with at(t,0,j*H):module(w/3)
  return
 for j in range(5):
  for t in centers(-w/2,w/2,6)[:5]:
   with at(t,s*(c-.81),.34+j*H,180 if s>0 else 0):module(w/6)
def approach(name,index,b,c,s,H,width):
 # Keep the original stairwell clear. FR uses the last south bay. Mo passes west of the stair.
 L=b-.425-width/6
 R=(b-.425 if s<0 else b-5.696)
 inner=c-11.46
 open_bay=(index==1 and s<0) or (index==2 and s>0)
 if index==1:a,d=WEST+311.4,EAST+311.4
 else:a,d=MOW+311.4,MOE+311.4
 for lv in range(5):
  z=.34+lv*H
  with mesh(name+'｜'+('北侧' if s>0 else '南侧')+str(lv+1)+'F·端厅',0,0,z):
   # Seal all end-bays towards their own classrooms.
   base('ivory',L+.067,s*(c-4.97),0,.136,7.632,H-.081)
   box('studyfloor',(L+R)/2,s*(c-5.367),-.018,R-L,9.448,.036)
   box('pearlwall',(L+R)/2,s*(c-5.302),3.799,R-L,9.412,.143)
   if not open_bay:
    if s<0:
     base('red',(L+R)/2,-c+.944,0,R-L,.377,H)
     for t in [-1,1]:window((L+R)/2+t*1.838,-c+.731,1.114,2.927,2.34,3,glass='glass2')
    with at((L+R)/2,s*(inner+2.485),0,0 if s>0 else 180):
     balconydoors(0,.04,0,R-L,1 if s>0 else 2,H,lv)
    continue
   if index==1:
    # Brick volume to the left, curtain-glass wall immediately beside the lecture rooms.
    base('red2',(L+a)/2,s*(c-4.73),0,a-L,8.431,H-.085)
    x=R-.011
    base('red',x,s*(c-5.448),0,.336,9.597,H)
    with at(x-.176,s*(c-5.9),0,-90):
     box('grano2',0,.02,1.065,7.918,.082,2.13)
     for t in [-2.79,.0,2.79]:glassblocks(t,-.061,.91,2.415,2.316)
    with at(a+.038,s*(c-4.882),0,90):
     for t in [-2.889,.0,2.889]:
      box('paper',t,0,1.727,1.117,.084,.805)
      box('oak',t,-.053,1.727,1.056,.049,.745)
      box('grano2',t,-.084,1.727,.973,.021,.67)
      box('schoolblue',t,-.103,1.692,.748,.017,.491)
    if lv not in LEVELS:wall('red',a,-c+.58,0,d,-c+.99,H-.1)
   else:
    base('pearlwall',R-.015,s*(c-5.223),0,.087,8.884,H-.13)
    if lv not in LEVELS:wall('red',L,c-.978,0,R,c-.58,H-.12)
   if lv in LEVELS:
    y=s*(c-.798)
    for x in (a+.144,d-.164):
     box('stuccoG',x,y,1.938,.279,.55,3.882)
     box('darkskirt',x,y,.134,.313,.566,.269)
    box('stuccoG',(a+d)*.5,y,3.633,d-a,.493,.906)
    box('graphite',(a+d)*.5,y-s*.293,3.391,.581,.107,.233)
    box('teal',(a+d)*.5,y-s*.358,3.391,.534,.047,.197)
    with at((a+d)*.5,y-s*.39,3.391,0 if s==1 else 180):
     thin_label(str(lv+1)+'F',0,0,0,.137,'white','英')
    for x in (a+.363,d-.363):box('darkskirt',x,s*(c-5.633),.003,.071,9.812,.006)
   if lv not in LEVELS:
    with at((a+d)/2,s*(c-1.016),0,0 if s>0 else 180):
     window(0,-.02,.962,d-a-.359,2.354,3,glass='glass3')
     box('grano2',0,-.106,.85,d-a-.226,.278,.117)
   for y in [3.989,7.522]:
    box('ledwhite',(a+d)*.5,s*(inner+y),3.646,1.286,.241,.062)
   if lv in LEVELS:
    with at((a+d)*.5,s*(inner+5.917)):
     area_light(0,0,3.48,93,2.881,label='连廊端厅')
def end_tower(name,b,gap,H,index):
 # The old glass-block corner was a closed cuboid in the middle of a walking lane.
 # Move it behind the outer rail and end it short of the cross-connector.
 w=2.839 if index==3 else 3.464
 with mesh(name+'｜院口玻璃砖竖窗',b-1.054,-gap/2+w/2+.18,.34,90):
  for j in range(5):
   box('red2',0,-.284,j*H+2.063,w,.956,H)
   window(0,-.824,.56+j*H,w-.47,3.08,4,glass='glass1',sill=False)
   with at(0,.213,j*H,180):glassblocks(0,-.018,.568,w-.37,3.037)
   for s in [-1,1]:base('red',s*(w/2-.085),-.313,j*H,.17,1.133,H)
def deck_shape():
 return unary_union([rect(WEST,MO,EAST,FR),rect(MOW,MO,EAST,MO_LANDING),rect(EAST,ZS,ZE,ZN)])
def bench_set():
 with mesh('露台｜编织椅',asset=True):
  for x in [-.221,.221]:
   pts=[(x,.222,.023),(x,-.14,.457),(x,-.263,.906)]
   beamline('ironG',pts,.025,.031)
   beam('ironG',(x,-.239,.03),(x,.208,.454),.024)
   beam('ironG',(x,-.239,.716),(x,.163,.651),.03)
   beam('ironG',(x,.163,.65),(x,.171,.427),.025)
  for k in range(6):box('seatG',0,k*.072-.137,.45,.434,.06,.026)
  for k in range(5):
   with at(0,-.17-.018*k,.573+k*.069):box('seatG',0,0,0,.434,.024,.058)
 with mesh('露台｜方桌',asset=True):
  for x in (-.51,.51):
   for y in (-.314,.314):beam('ironG',(x,y,0),(x*.9,y*.92,.719),.038)
   beam('ironG',(x*.91,-.345,.711),(x*.91,.345,.711),.046)
  for u in centers(-.416,.416,11):box('seatG',0,u,.762,1.238,.068,.043)
def screen(x,y,z,w):
 # A real diagonal lattice set into an opening in the red-brick parapet.
 with at(x,y,z,180):
  base('deep',0,.0,.0,w,.264,.554)
  base('red',0,.0,1.224,w,.264,.438)
  for s in (-1,1):box('red',s*(w/2-.185),0,.888,.373,.264,.675)
  box('coping',0,0,1.672,w,.294,.055)
  a=w*.5-.37;h=.335
  for s in (-1,1):
   box('grano',s*a,-.079,.889,.052,.154,.711)
   box('grano',0,-.079,.889+s*h,2*a,.154,.053)
   for t in np.arange(-a-h+.145,a+h-.032,.247):
    l,r=max(-a,t-h),min(a,t+h)
    beam('grano3',(l,-.082,.889+s*(l-t)),(r,-.082,.889+s*(r-t)),.031)

def walkdeck(j):
 z=FLOOR+j*H
 name=str(j+1)+'F'
 roof=j==TERRACE
 group('24 三院连廊｜'+name+(' 露台' if roof else ' 架空层'))
 shape=deck_shape()
 with mesh('三院｜'+name+'楼板、压顶和地坪',0,0,z):
  poly('terraceG' if roof else 'porcelainG',shape,.006,.084)
  poly('stuccoG',shape,-.078,.322)
  # Continuous border with true mitres, interrupted only at the access thresholds.
  joins=unary_union([rect(WEST,FR-.496,EAST,FR+.42),rect(MOW,MO-.381,MOE,MO+.464),rect(ZE-.468,ZS,ZE+.28,ZN)])
  border=shape.buffer(-.304,join_style=2).difference(shape.buffer(-.423,join_style=2))
  poly('groutG' if roof else 'darkskirt',border.difference(joins),.009)
  for axis in [0,1]:
   for t in np.arange((-293 if not axis else -38.41),(-272 if not axis else -15),.902):
    strip=rect(t,-39,t+.009,-15) if not axis else rect(-294,t,-272,t+.009)
    poly('tileG' if roof else 'groutG',shape.intersection(strip),.008)
  # Each end of the guard meets a jamb, with no rail across any of the three corridors.
  for a,b in [((WEST,FR),(WEST,MO_LANDING)),((WEST,MO_LANDING),(MOW,MO_LANDING)),((MOW,MO_LANDING),(MOW,MO)),((MOE,MO),(EAST,MO)),
              ((EAST,MO),(EAST,ZS)),((EAST,ZS),(ZE,ZS)),((EAST,ZN),(EAST,FR)),((ZE,ZN),(EAST,ZN))]:
   ln=dist(a,b)
   start=(*a,0);end=(*b,0)
   beam('stuccoG',off(start,(0,0,-.203)),off(end,(0,0,-.203)),.181,.492)
   beam('grano2',off(start,(0,0,.162 if roof else .093)),off(end,(0,0,.162 if roof else .093)),.214,.344 if roof else .201)
   beam('pearlwall',off(start,(0,0,.345 if roof else .196)),off(end,(0,0,.345 if roof else .196)),.238,.042)
   if roof and a==(ZE,ZN):continue
   rise=.322 if roof else .185
   rail(off(start,(0,0,rise)),off(end,(0,0,rise)),1.206-rise,1.522,'ironG',.048,3,not roof,.074)
  if j>1:
   for x0,y0 in [(-287.024,t) for t in [-18.191,-22.804,-27.429,-32.442,-36.05]]+[(-281.75,-18.119),(-277.231,-18.119)]:
    box('cc',x0,y0,-.411,.592,.592,.053)
    box('ledwhite',x0,y0,-.453,.513,.513,.037)
  if roof:
   for t in centers(EAST,ZE,4):screen(t,ZN-.036,0,(ZE-EAST)/4)
   # A bench overlooking the southern courtyard.
   for u in (-282.58,-278.953):
    for x in (u-.875,u+.875):
     box('grano3',x,ZS+.463,.224,.16,.434,.423)
    for v in (-.172,-.054,.064,.182):
     box('seatG',u,ZS+.463+v,.452,2.297,.107,.049)
 with mesh('三院｜'+name+'框柱与廊下边梁',0,0,z):
  h=H-.395
  for x,y in [(WEST,v) for v in [-15.346,-20.117,-26.434,-32.472]]+[(EAST,v) for v in [-15.515,-20.115,-26.434,-32.472,-38.172]]+[(MOW,t) for t in (-32.51,-38.13)]+[(x,y) for x in [-278.531,-272.52] for y in [ZS,ZN]]:
   box('stuccoG',x,y,-H+h*.5,.411,.438,h+.004)
   box('paperG',x,y,-.597,.481,.491,.408)
   box('grano3',x,y,-H+.178,.445,.478,.36)
   if j==1:base('grano',x,y,-z+.079,.549,.574,.291)
  for y in [-20.115,-26.434,-32.472]:
   box('stuccoG',(WEST+EAST)*.5,y,-.518,EAST-WEST,.329,.283)
  for x in [-278.531,-272.52]:box('stuccoG',x,(ZS+ZN)*.5,-.54,.357,ZN-ZS,.293)
 if roof:
  for x,y,rot in [(-288.421,-24.472,90),(-288.421,-30.326,90),(-291.811,-33.986,0)]:
   with at(x,y,z+.014,rot):
    put('露台｜方桌')
    for v in (-.779,.779):
     for u in [-.317,.317]:put('露台｜编织椅',u,v,0,0 if v<0 else 180)
 else:
  for x,y in [(-287,-19.47),(-287,-30.37),(-278,-18.17)]:
   area_light(x,y,z+3.573,135,3.46,(1,.98,.923),label='跨院走廊')
def lecturebridge():
 group('03 芙蓉书院')
 # The auditorium has its own structural footprint, separate from all three end bays.
 with mesh('架空玻璃讲堂｜翠色屋顶',-279.43,-5.636):
  a=4.749;b=8.979
  base('pathstone',0,0,.087,2*a+.357,2*b+.432,.148)
  for s in [-1,1]:
   for p in [-7.54,.0,7.54]:cyl('ivory',s*3.725,p,.228,.398,4.036,n=18)
  for lv in range(1,5):
   h=.34+H*lv
   box('ironLight',0,0,h-.18,2*a,2*b,.36)
   box('coping',0,0,h-.378,2*a+.076,2*b+.083,.101)
  for angle in range(0,360,90):
   w,d=(a*2,b) if angle%180==0 else (b*2,a)
   with at(0,0,0,angle):
    for j in [1,2,3]:
     h=.34+j*H
     curtain(0,-d,h,w,3.79,round(w/1.257),3,'ironLight','reflect',th=.074)
     box('silver',0,-d-.007,h+2.872,w,.156,.11)
     box('powderG',0,-d-.008,h+3.448,w,.131,.642)
     for u in points(-w/2,w/2,round(w/1.257)+1):box('ironLight',u,-d-.085,h+3.352,.059,.111,.799)
    box('cc',0,-d,17.119,w,.238,.302)
  base('topG',0,0,17.031,2*a-.249,2*b-.24,.071)
  for j in range(4):
   with at(2.0,j*3.47-5,.238,90):
    for x in (-1.3,1.3):
     beam('silver',(x,-.44,0),(x,.37,2.21),.07)
     beam('silver',(x,.77,0),(x,.25,1.83),.061)
    box('silver',0,0,1.29,2.97,.096,1.74)
    box('ivory',0,-.06,1.21,2.85,.035,1.46)
    box('schoolblue',0,-.061,2.054,2.81,.077,.149)
    for v in range(4):box('cc2',-.21,-.091,1.81-v*.16,2.12,.013,.026)
 with mesh('三院间｜砖铺中庭'):
  slab('plaza',-298,-36.58,-265,38.36,.061)
  for y in range(-34,39,6):box('ivorypath',-281.25,y,.065,32.69,.326,.012)
  for x in range(-295,-266,6):box('ivorypath',x,.83,.071,.295,74.24,.016)
 bench_set()
 for j in LEVELS:walkdeck(j)
 cam('11 三院之间的玻璃讲堂',(-266.31,14.562,2.74),(-283.97,1.56,8.58),26)

def academy_views():
 cam('100 二楼跨院长廊',(-287.315,-15.893,6.128),(-286.53,-30.49,5.968),20)
 cam('101 子云连廊入口',(-272.927,-17.767,10.299),(-286.233,-18.31,10.255),21)
 cam('102 墨池连廊转角',(-290.942,-38.554,10.281),(-288.347,-33.261,10.064),21.24)
 cam('103 四楼露台',(-286.736,-16.714,14.493),(-287.584,-27.433,13.951),21)
 cam('104 露台花窗与书院',(-284.717,-19.314,14.453),(-274.67,-17.867,14.297),20.47)
 cam('105 子云横翼教室',(-228.78,-22.31,10.302),(-224.861,-27.882,10.072),20)
 cam('106 芙蓉五楼连桥',(-287.24,12.72,18.633),(-287.74,1.427,18.403),21.24)
 cam('107 三院交会处',(-265.168,-34.086,37.128),(-285.307,-18.509,10.76),22)
 cam('108 连廊与教学楼',(-305.478,-25.445,8.368),(-284.674,-20.481,9.462),24)
