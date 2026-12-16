"""The three academies. Five-level, open-sided galleries around planted courts."""
from bays import *
from schoolstairs import stair_core,XHALF,CX,Y0,Y2
from flora import tree,bush,hedge,planter
H=4.17
from roomkit import classroom,legacy_stream
from skywalks import exterior,approach,end_tower,lecturebridge,link_offsets,LEVELS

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
    exterior(width,c,s,H,index)
    # side wall wrapping the outer end
    if s==1:
     # The last exterior bay wraps round the stair glazing. No opaque masonry behind it.
     xL=b-.425-width/6
     xR=b-CX-XHALF
     if index!=2:wall('red',xL,c-1.061,.32,xR,c-.68,H*5+.273)
     wall('red',b-CX+XHALF,c-1.061,.32,b-.308,c-.68,H*5+.273)
     with at(b-.52,c-wing,.32,90):
      base('red',3.583,-.095,0,7.18,.36,5*H-.12)
      box('red2',3.698,-.224,10.51,5.24,.184,20.84)
      for j in range(5):
       window(.813,-.188,j*H+.91,1.13,2.83,2,'frame','glass2',thin=True)
    elif index!=1:
     with at(b-.5,(c-wing*.5)*s,.32,90):
      base('red',0,.22,0,wing-.57,.57,5*H-.12)
      box('red2',s*1.94,-.077,10.51,4.72,.26,20.9)
      for j in range(5):
       window(-s*4.02,-.145,j*H+.91,1.35,2.83,2,'frame','glass2',thin=True)
    base('red2',-b+.352,s*(c-wing*.5),.31,.119,wing-.6,5*H)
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
   approach(name,index,b,c,s,H,width)
   with mesh(label+' · 五层廊道与玻璃砖'):
    # External corridor opens toward the court. Two metre deep walkway.
    with at(0,s*(c-wing),.34,0 if s==1 else 180):
     span=w-1.2
     def breaks(n):
      a=s*(-b+10.46)
      e=s*(b-2.88)
      return [(a-1.12,a+1.12),(e-1.36,e+1.36)]
     arcade(0,0,0,span,0,8,H,5,dep=2.47,detail=1,open_end=s==1,gaps=breaks)
     for j in range(5):
      z=j*H
      box('studyfloor',0,1.321,z-.016,span,2.342,.042)
      if j>0:
       for k,u in enumerate(centers(-span*.5,span*.5,8)):
        if k==3:continue
        # At the stair mouth the edge beam finishes below the walking surface.
        box('red2',u,-.096,z-.345,span/8-.09,.29,.67)
        if k in [1,2,5,6] and k!=(1 if s>0 else 6):
         box('hedge',u,-.155,z+.196,span/8-.62,.22,.205)
         for m in range(7):
          xx=u+rng.uniform(-span/18,span/18)
          sphere('hedge' if m%2 else 'hedge2',xx,-.247,z+.09,.19,.14,rng.uniform(.124,.47),5,3,jitter=.25)
     if s==1:
      xend=b-CX-XHALF-.207 if index!=2 else b-.425-width/6+.14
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
   # Five classroom bays, the remaining bay serves the stair, services and cross-passages.
   for lv in range(5):
    for i,t in enumerate(centers(-width/2,width/2,6)[:5]):
     classroom(label,index,lv,i+1+(0 if s==1 else 6),t,s*(c-4.97),.34+H*lv,-90*s,width/6,7.56,index==1 and s==1 and i==2 and lv==0)
  # Return rooms stop inside the gallery edge beams, even by the top of the blackboard.
  clear=gap-.536
  for lv in range(5):
   for i,t in enumerate(centers(-clear*.5,clear*.5,3)):
    classroom(name+'｜横翼',index,lv,12+i,-b+5.12,t,.34+H*lv,0,clear/3,8.05)
  with mesh(name+'｜西侧教学翼与内院柱列'):
   # wide linking wing
   with at(-b+.64,0,.34,-90):
    for j in range(5):
     for t in [-1,1]:
      with at((gap/2+5.53)*t,-.616,j*H):bay(0,0,0,11.06,H,'academy_edge','red',detail=0)
     for t in centers(-gap/2,gap/2,3):
      exterior(gap,0,0,H,index,west=(t,j))
     box('cc',0,5.212,j*H-.148,gap,10.282,.276)

   with at(-b+11.75,0,.34,90):
    arcade(0,0,0,gap,0,3,H,5,dep=2.51,detail=2)
    for j in range(5):
     box('studyfloor',0,1.23,j*H-.016,gap,2.32,.042)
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
    arcade(0,0,0,gap+.46,0,3,H,4,dep=3.08,pill=.642,detail=2,gaps=lambda j:link_offsets(index,j))
    for j in range(1,5):
     box('studyfloor',0,1.51,j*H-.015,gap,2.88,.044)
     if j==4:
      for s0 in (-1,1):
       box('grano2',0,1.53+1.305*s0,j*H+.297,gap,.239,.594)
       box('grano',0,1.53+1.305*s0,j*H+.601,gap,.279,.036)
       rail((-gap/2,1.53+1.305*s0,j*H+.60),(gap/2,1.53+1.305*s0,j*H+.60),.609,1.502,'ironLight',.045,2,False,.069)
    for j in range(1,4):
     rail((-gap/2,2.94,H*j),(gap/2,2.94,H*j),1.14,1.45,pickets=True)
    for j in range(4):
     for u in centers(-gap*.5,gap*.5,4):box('striplight',u,1.61,(j+1)*H-.32,1.07,.195,.074)
    box('grano2',0,-.2,4.94,gap/3,.29,2.53)
    plaque(name,0,-.37,4.98,gap/3-.97,1.92,'seal','wht',fontsize=1.31)
    base('grano2',0,1.49,-.28,gap,3.63,.32)
    stairs(0,-1.53,-.29,gap,1.34,.31,2)
  stair_core(name,b,gap*.5,H,index)
  end_tower(name,b,gap,H,index)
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
def academies():
 for j,spec in enumerate([('芙蓉书院',-311.4,7.91,54.27,47.38,0,1),('墨池书院',-311.4,-61.26,55.71,47.02,0,2),('子云书院',-247.21,-25.51,52.96,48.36,180,3)]):
  with legacy_stream([5884,5882,5887][j]):academy(*spec)
 with legacy_stream(962):lecturebridge()
