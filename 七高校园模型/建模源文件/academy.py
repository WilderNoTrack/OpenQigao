"""The three academies. Five-level, open-sided galleries around planted courts."""
from bays import *
from schoolstairs import stair_core,XHALF,CX,Y0,Y2
from flora import tree,bush,hedge,planter
H=4.17
def deskset():
 if '课桌椅' in meshes:return
 with mesh('课桌椅',asset=True):
  box('teal',0,0,.756,.665,.468,.045)
  box('pale',0,0,.779,.631,.434,.011)
  box('cc',0,0,.628,.571,.373,.15)
  box('shade',0,-.194,.651,.5,.018,.089)
  for s in [-1,1]:
   beam('ironLight',(.249*s,0,.64),(.249*s,0,.044),.044)
   box('ironLight',s*.249,0,.041,.039,.453,.045)
   box('ironLight',s*.165,-.401,.219,.029,.035,.394)
   box('ironLight',s*.165,-.624,.426,.029,.035,.782)
   box('ironLight',s*.165,-.51,.034,.04,.37,.036)
  box('teal',0,-.486,.432,.407,.38,.044)
  box('court',0,-.625,.726,.417,.049,.202)
def classroom(name,x,y,z,rot):
 deskset()
 with mesh(name+'｜教室内部示意',x,y,z,rot):
  box('ivorypath',0,0,-.049,8.64,8.58,.116)
  box('paper',0,0,3.83,8.7,8.7,.18)
  for s in [-1,1]:
   box('paper',0,4.32*s,1.95,8.8,.17,3.90)
  box('oak',0,3.4,.085,6.6,1.49,.157)
  box('silver',0,4.175,1.82,6.08,.142,1.67)
  box('chalk',0,4.076,1.82,5.93,.071,1.48)
  box('silver',0,3.99,1.02,5.99,.22,.085)
  box('charcoal',0,3.96,1.91,2.52,.132,1.45)
  box('navy',0,3.877,1.91,2.4,.013,1.31)
  text3('审是迁善    模范群伦',0,4.2,3.21,.352,'sign','书',1.31,.021)
  box('walnut',.12,3.16,.629,1.25,.636,.91)
  box('oak',.12,3.16,1.126,1.46,.746,.116)
  box('grano2',0,-3.74,1.108,8.14,.73,2.22)
  for u in centers(-4,4,14):
   for j in range(4):
    box('maple',u,-3.344,.29+j*.54,.565,.061,.531)
    box('silver',u+.212,-3.294,.323+j*.54,.034,.044,.121)
  for i in [-3,-1.5,0,1.5,3]:
   box('striplight',i,1.66,3.657,.216,1.4,.061)
   box('striplight',i,-1.45,3.657,.216,1.4,.061)
  for u in [-1.7,1.7]:
   cyl('cc',u,0,3.27,.039,.5)
   cyl('pale',u,0,3.21,.13,.121)
   for a in [0,120,240]:
    with at(u,0,3.24,a):box('ivory',.436,0,0,.749,.143,.025)
  with at(-3.47,0,0,90):
   box('paper',0,0,1.905,8.64,.128,3.78)
   for d in [-2.12,2.12]:window(d,-.099,.91,3.81,2.46,4,'ironLight','glass3',.22,True,.042)
   for d in points(-4.02,4.02,5):
    for j in range(7):
     box('drape2' if j%2 else 'drape',d+.07*j,-.29-(j%2)*.052,2.08,.08,.141,3.13)
  with at(3.47,0,0,-90):
   box('ivory',0,0,1.905,8.64,.128,3.78)
   for d in [-2.81,.23]:
    window(d,-.07,1.32,2.70,1.64,3,thin=True)
   box('oak',2.93,-.081,1.27,1.07,.071,2.51)
   window(2.93,-.131,1.29,.61,1.08,1,transom=0,sill=False)
   box('silver',2.61,-.186,1.01,.172,.126,.04)
  for u in [-1.84,1.84]:
   area_light(0,u,3.41,146,3.23,label='教室灯组')
  area_light(-3.02,.23,2.23,238,2.75,(.76,.89,1),(1,0,-.54),'窗边天光')
  for j in range(6):
   for u in [-2.956,-2.239,-1.288,-.58,.58,1.288,2.239,2.956]:
    if rng.random()<.33:box('paper',u,2.01-j*.888,.798,.25,.35,.025)
 with at(x,y,z,rot):
  for j in range(6):
   for u in [-2.956,-2.239,-1.288,-.58,.58,1.288,2.239,2.956]:
    put('课桌椅',u,2.01-j*.888,.012,name=name+'｜课桌')
def academy(name,x,y,w,d,angle,index):
 # In the template, the open edge of the U faces east.
 group('0%d '%(index+2)+name)
 b=w/2;c=d/2;wing=11.46;gap=d-2*wing
 with at(x,y,0,angle):
  for s in [-1,1]:
   label=name+('｜北排' if s*cos(radians(angle))>0 else '｜南排')
   with mesh(label+' · 外墙与窗台'):
    width=w-.85
    yy=(c-.81)*s
    for j in range(5):
     z=.35+H*j
     if s==1:
      # Cut a continuous shaft through every floor. The outside galleries have their own slabs.
      floor=rect(-width/2-.04,c-wing+.28,width/2+.04,c-.275)
      cut=rect(b-CX-XHALF,c-wing+Y0,b-CX+XHALF,c-wing+Y2)
      poly('pale',floor.difference(cut),z-.058,.253)
     else:box('pale',0,s*(c-wing*.5),z-.166,width+.08,wing-.55,.29)
    outer=0 if s==-1 else 180
    facade(0,yy,.33,width,outer,6,5,H,'academy','red' if index!=2 else 'red2',skip=lambda i,l:s==1 and i==0)
    # side wall wrapping the outer end
    if s==1:
     # The last exterior bay wraps round the stair glazing. No opaque masonry behind it.
     xL=b-.425-width/6
     xR=b-CX-XHALF
     wall('red',xL,c-1.061,.32,xR,c-.68,H*5+.273)
     wall('red',b-CX+XHALF,c-1.061,.32,b-.308,c-.68,H*5+.273)
     with at(b-.52,c-wing,.32,90):
      base('red',3.583,-.095,0,7.18,.36,5*H-.12)
      box('red2',3.698,-.224,10.51,5.24,.184,20.84)
      for j in range(5):
       window(.813,-.188,j*H+.91,1.13,2.83,2,'frame','glass2',thin=True)
    else:
     with at(b-.5,(c-wing*.5)*s,.32,90):
      base('red',0,.22,0,wing-.57,.57,5*H-.12)
      box('red2',s*1.94,-.077,10.51,4.72,.26,20.9)
      for j in range(5):
       window(-s*4.02,-.145,j*H+.91,1.35,2.83,2,'frame','glass2',thin=True)
    base('red2',-b+.6,s*(c-wing*.5),.31,.58,wing-.6,5*H)
    box('grano3',0,s*(c-.78),.231,width,.82,.442)
    for j in range(5):
     for u in centers(-b+1,b-1,5):
      if j>0 and int(abs(u))%3==1:
       ac(u,yy+s*.41,j*H+.72)
    if s==1 and index==1:
     # Tall ceremonial lettering on a brick end wall.
     with at(b-.15,c-wing+3.81,0,90):
      box('red',0,.12,10.79,6.09,.557,20.76)
      text3('全球视野',1.04,-.17,14.57,1.34,'ivory','书',1.23,.127,vertical=True)
      text3('中国脊梁',-.84,-.17,12.21,1.34,'ivory','书',1.23,.127,vertical=True)
   with mesh(label+' · 五层廊道与玻璃砖'):
    # External corridor opens toward the court. Two metre deep walkway.
    with at(0,s*(c-wing),.34,0 if s==1 else 180):
     span=w-1.2
     arcade(0,0,0,span,0,8,H,5,dep=2.24,detail=1,open_end=s==1)
     for j in range(5):
      z=j*H
      if s==1:
       L=span/2+b-CX-XHALF-.209
       balconydoors((L-span)/2,2.54,z,L,11,H,j)
      else:balconydoors(0,2.54,z,span,12,H,j)
      if j>0:
       for k,u in enumerate(centers(-span*.5,span*.5,8)):
        if k==3:continue
        # At the stair mouth the edge beam finishes below the walking surface.
        box('red2',u,-.096,z-(.341 if s==1 and k==7 else .234),span/8-.09,.29,.67)
        if k in [1,2,5,6]:
         box('hedge',u,-.155,z+.196,span/8-.62,.22,.205)
         for m in range(7):
          xx=u+rng.uniform(-span/18,span/18)
          sphere('hedge' if m%2 else 'hedge2',xx,-.247,z+.09,.19,.14,rng.uniform(.124,.47),5,3,jitter=.25)
     if s==1:
      xend=b-CX-XHALF-.207
      # Bridge and approach landings meet along the complete clear width.
      for j in range(5):
       with at(0,0,H*j):
        box('velvet',xend-.597,2.488,1.024,.795,.22,1.833)
        for z in [.39,1.517]:box('scarlet',xend-.597,2.363,z,.68,.043,.447)
        box('silver',xend-.901,2.329,1.51,.036,.04,.162)
        text3('消火栓',xend-.597,2.328,1.539,.137,'wht','黑',1.04,.012)
        rail((span/2-span/8+.19,.026,0),(b-4.48,.026,0),1.03,1.48,'iron',nbar=3)
     for u in [-span*.5+span*3/8]:
      for j in range(5):
       glassblocks(u,-.225,j*H+.24,1.23,3.42,1)
       for a in (-1,1):box('ivory',u+a*.66,-.182,j*H+2.04,.18,.22,4.04)
     for u in [-span/2+.3,span/2-.3]:
      box('ivory',u,-.061,H*2.5,.73,.21,H*5)
   with mesh(label+' · 四坡青瓦顶'):
    hip(0,s*(c-5.94),w,12.44,21.41,2.16,'tile2' if index==1 else 'tile')
    for u in [-8.61,9.4]:
     box('cc2',u,(c-6)*s,23.38,.17,.37,.64)
   # A fitted teaching room in the middle of the north wing. All outer galleries connect.
   if s==1:
    classroom(name,-.0,c-4.85,.35,-90)
    p=coord(-3.14,c-2.22,2.09);q=coord(3.51,c-5.31,1.91)
    if index==1:cam('08 普通教室',p,q,21)
  with mesh(name+'｜西侧教学翼与内院柱列'):
   # wide linking wing
   facade(-b+.64,0,.34,d-.8,-90,6,5,H,'academy','red',detail=False)
   base('red',-b+4.27,0,.35,6.25,gap+.18,H*5)
   with at(-b+11.75,0,.34,90):
    arcade(0,0,0,gap,0,3,H,5,dep=2.51,detail=2)
    for j in range(5):
     balconydoors(0,2.57,j*H,gap,6,H,j)
     if j:
      box('red',0,-.14,j*H-.32,gap,.27,.62)
   # low screen in the court
   if index==2:
    with at(-b+12.4,0,.35,90):
     screen=rect(-5,0,5,3.18)
     for t in [-2.19,2.19]:screen=screen.difference(rect(t-1.79,1.31,t+1.79,2.69))
     profile('grano2',screen,-.16,.28)
   hip(-b+6.11,0,12.49,d,21.39,2.17)
  with mesh(name+'｜院门和多层空中连桥'):
   # Tall open trabeated gateway, name plate on second level
   with at(b-1.32,0,.34,90):
    arcade(0,0,0,gap+.46,0,3,H,5,dep=3.08,pill=.642,detail=2)
    rail((-(gap+.44)/2,2.91,5*H),((gap+.44)/2,2.91,5*H),1.02)
    for j in range(1,5):
     rail((-gap/2,2.94,H*j),(gap/2,2.94,H*j),1.14,1.45,pickets=True)
    for j in range(5):
     for u in centers(-gap*.5,gap*.5,4):box('striplight',u,1.61,(j+1)*H-.32,1.07,.195,.074)
    box('grano2',0,-.2,4.94,gap/3,.29,2.53)
    plaque(name,0,-.37,4.98,gap/3-.97,1.92,'seal','wht',fontsize=1.31)
    base('grano2',0,1.49,-.28,gap,3.63,.32)
    stairs(0,-1.53,-.29,gap,1.34,.31,2)
    rail((-gap/2,0,5*H),(gap/2,0,5*H),1.0)
  stair_core(name,b,gap*.5,H,index)
  with mesh(name+'｜玻璃砖转角'):
   with at(b-2.69,-gap*.5+1.6,.34,90):
    for j in range(5):
     box('red2',.02,-2.49,j*H+2,4.5,3.99,H)
     window(.04,-4.53,.56+j*H,3.66,3.08,4,glass='glass1',sill=False)
     glassblocks(0,-.39,j*H+.53,3.56,3.15,1)
     with at(-2.25,-2.56,0,-90):window(0,-.055,.49+j*H,3.46,3.11,3,glass='reflect1')
  orient0=cos(radians(angle))
  def yard(xx,yy):return (x+orient0*xx,y+orient0*yy,0)
  with mesh(name+'｜内院步道、树池与石凳'):
   wall('pathstone',-b+11.24,-gap*.5,.018,b+.24,gap*.5,.151)
   # gently curving inlaid path around two planted beds
   for xx,yy,ww,dd in [(-3.12,2.59,12.11,9.31),(10.6,-4.43,8.93,6.04)]:
    s=rounded(xx,yy,ww,dd,2.66)
    poly('grano',s,.282,.15)
    poly('lawn2',s.buffer(-.246),.286)
    if not index==2:
     for k in range(2):
      xp,yp,_=yard(xx-2+4*k,yy+.21*k)
      tree(xp,yp,10.33+rng.random()*6,3.76,'乔木',.287)
    else:
     xp,yp,_=yard(xx+.55,yy)
     tree(xp,yp,13.42,4.22,'香樟',.28)
    for k in range(4):
     xp,yp,_=yard(xx+rng.uniform(-.37*ww,.37*ww),yy+rng.uniform(-.25*dd,.25*dd))
     bush(xp,yp,.68,1.18,'深绿',.28)
   for xx,yy in [(-10,6),(-9,-4.5),(5.5,6.33),(11.9,4.7)]:
    box('grano2',xx,yy,.592,2.56,.662,.164)
    for sg in [-1,1]:box('cc',xx+sg*.93,yy,.349,.31,.53,.41)
  area_light(2,1,18,2850,14,(.89,.94,1),label='书院天光')
  if index==1:
   cam('07 芙蓉书院入口',coord(b+19,3.48,1.92),coord(b-4,1.11,9.25),26)
   cam('09 书院上层外廊',coord(-b+7.13,gap/2+1.41,10.38),coord(b,gap/2-.98,9.64),22)
  if index==3:
   cam('10 子云书院内院',coord(13.4,1.17,3.32),coord(-2,-2.3,8.5),21)
def lecturebridge():
 group('03 芙蓉书院')
 with mesh('架空玻璃讲堂｜翠色屋顶',-279.95,-6.31):
  base('pathstone',0,0,.045,17.66,21.71,.25)
  for s in [-1,1]:
   for p in [-7.54,.0,7.54]:
    cyl('ivory',s*5.66,p,.29,.49,4.14,n=18)
  for h in [4.28,8.34,12.4,16.46]:
   box('ironLight',0,0,h-.182,15.71,19.63,.37)
   box('coping',0,0,h-.426,15.82,19.67,.18)
  for a in range(0,360,90):
   w,d=(15.62,9.79) if a%180==0 else (19.56,7.84)
   with at(0,0,0,a):
    for h in (4.28,8.34,12.4):
     curtain(0,-d,h,w,3.64,round(w/1.29),3,'ironLight','reflect',th=.085)
    box('cc',0,-d,16.566,w,.28,.376)
  base('lawn3',0,0,16.52,15.38,19.26,.063)
  for j in range(4):
   with at(2.52,j*3.47-5,.33,90):
    for x in (-1.3,1.3):
     beam('silver',(x,-.44,0),(x,.37,2.21),.07)
     beam('silver',(x,.77,0),(x,.25,1.83),.061)
    box('silver',0,0,1.29,2.97,.096,1.74)
    box('ivory',0,-.06,1.21,2.85,.035,1.46)
    box('schoolblue',0,-.061,2.054,2.81,.077,.149)
    for v in range(4):
     box('cc2',-.21,-.091,1.81-v*.16,2.12,.013,.026)
 with mesh('连桥｜大跨走廊和花槽'):
  for xx,yy,a,l in [(-280.15,-27.3,90,21.24),(-291.23,-27.54,0,24.4),(-275.45,-36.3,0,8.2)]:
   with at(xx,yy,.283,a):
    for j in range(1,5):
     box('grano2',0,0,j*H-.2,l,2.98,.42)
     for s in [-1,1]:
      rail((-l/2,s*1.36,j*H),(l/2,s*1.36,j*H),1.16,1.44,nbar=3,pickets=True)
    for t in points(-l*.5,l*.5,round(l/6)+1):
     for s in (-1,1):
      base('ivory',t,s*1.31,.0,.432,.38,4*H)
 with mesh('三院间｜砖铺中庭'):
  slab('plaza',-298,-36.58,-265,38.36,.061)
  for y in range(-34,39,6):box('ivorypath',-281.25,y,.065,32.69,.326,.012)
  for x in range(-295,-266,6):box('ivorypath',x,.83,.071,.295,74.24,.016)
 cam('11 三院之间的玻璃连桥',(-265,13.8,2.57),(-285,1.45,8.49),27)
def academies():
 academy('芙蓉书院',-311.4,7.91,54.27,47.38,0,1)
 academy('墨池书院',-311.4,-61.26,55.71,47.02,0,2)
 academy('子云书院',-247.21,-25.51,52.96,48.36,180,3)
 lecturebridge()
