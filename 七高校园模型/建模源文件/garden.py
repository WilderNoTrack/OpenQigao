"""曦园与南侧墨池。错缝筒瓦、攒尖重檐、曲廊、美人靠及透窗。"""
from bays import *
from flora import tree,bush,leafpack,hedge
R=random.Random(9723)
def upturned_roof(x,y,z,r,rise,n=6,top=.0,finial=True,rot=0):
 # Loosely radiating tile rows under a swept eave. Ridge beam ends turn up.
 with at(x,y,z,rot):
  ang=pi/n
  for j in range(n):
   with at(0,0,0,j*360/n):
    def p(u,t,extra=0):
     radius=lerp(r,top,t)
     return (radius*sin(ang)*u,-radius*cos(ang),rise*(.39*t+.61*t*t)+r*.197*(1-t)**3*abs(u)**3.2+extra)
    N=round(2*r*sin(ang)/.179)
    U=points(-1,1,N+1)
    T=points(0,1,10)
    for k,u in enumerate(U):
     for i in range(9):
      a,b=T[i:i+2]
      if k<N:
       v=U[k+1]
       if top==0 and i==8:tri('tile3',p(u,a),p(v,a),p(v,b))
       else:quad('tile3',p(u,a),p(v,a),p(v,b),p(u,b))
       if i==0:
        quad('rafter',p(u,0),p(u,0,-.157),p(v,0,-.157),p(v,0))
        beam('walnut',p(u,.01,-.137),p(v,.01,-.137),.125,.195)
      if i<7 or top>.2:
       rod('ridge',p(u,a,.032),p(u,b,.032),.055*(1-a*.72),.055*(1-b*.72),6,False,True)
     if k<N:
      rod('ridge',p(u,0,.014),p(u,.036,.014),.078,.075,8,True,True)
      if k%2==0:
       path3('walnut',[p(u,t,-.119) for t in T[:7]],.062,n=6)
    ps=[p(1,t,.109) for t in T]
    ps.insert(0,off(ps[0],(.081,-.153,.174)))
    ps.insert(0,off(ps[0],(.031,-.065,.256)))
    path3('ridge',ps,.119,n=9)
    sphere('ridge',*ps[0],.103,.099,.13,n=7,l=4)
    path3('rafter',[p(1,t,-.14) for t in T],.123,n=7)
  if finial:
   cyl('ridge',0,0,rise-.15,.332,.327,n=12,top=.207)
   cyl('tile3',0,0,rise+.125,.241,.36,n=12,top=.078)
   sphere('ridge',0,0,rise+.46,.126,.126,.214,n=10,l=7)
def bracket(x,y,z):
 box('walnut',x,y,z,.36,.54,.153)
 for side in [-1,1]:
  box('rafter',x+side*.234,y,z+.138,.189,.328,.163)
  box('walnut',x,y+.169*side,z+.226,.317,.49,.108)
  beam('walnut',(x+.12*side,y,z-.18),(x+.642*side,y,z+.365),.121)
 box('rafter',x,y,z+.326,1.24,.269,.12)
def balustrade_curve(length,z,sg=1,seat=True):
 # Curved bench supports referenced to a walk running along local X
 n=max(4,round(length/.24))
 if seat:
  for i in range(3):box('walnut',0,-sg*.14*(i+1),z+.427,length,.145,.066)
  box('rafter',0,-sg*.121,z+.334,length,.23,.125)
 for j in range(n):
  x=-length/2+(j+.5)*length/n
  if seat and j%4==2:box('rafter',x,-sg*.237,z+.225,.118,.376,.444)
  if seat:
   chain=[(x,sg*y,z+h) for y,h in [(-.051,.44),(-.015,.61),(.058,.81),(.115,.998),(.102,1.078)]]
   beamline('rafter',chain,.061,.063)
  else:box('rafter',x,0,z+.509,.051,.063,.914)
 box('walnut',0,.09*sg if seat else 0,z+1.088,length,.15,.114)
 box('rafter',0,-.014*sg,z+.12,length,.132,.101)
def pavilion(label,x,y,h,diam=7.8,tiers=2,n=6,rot=0):
 # Radius is measured to eave tips. Lower ring and upper light well are independent.
 with mesh(label,x,y,0,rot):
  area_light(0,0,h+3.035,72,2.44,(1,.894,.745),label='亭内漫射光')
  r=diam/2;rc=r*.675;inside=rc*.74
  def loop(radius):return [(radius*sin((2*i-1)*pi/n),-radius*cos((2*i-1)*pi/n)) for i in range(n)]
  poly('grano',loop(rc+.48),h,.317,'grano3')
  for u,v in loop(rc):
   cyl('stepDark',u,v,.01,.226,h+.12,n=12)
   cyl('grano2',u,v,h,.249,.24,n=12,top=.2)
   cyl('rafter',u,v,h+.23,.146,3.19,12,.116,True)
   bracket(u,v,h+2.94)
  w=2*rc*sin(pi/n)
  for j in range(n):
   with at(0,0,h,j*360/n),at(0,-rc*cos(pi/n)):
    box('rafter',0,0,3.26,w+.17,.237,.263)
    box('paper',0,0,3.02,w-.326,.123,.274)
    box('walnut',0,0,2.83,w,.143,.105)
    for end in [-1,1]:
     beam('walnut',(end*(w/2-.056),0,2.12),(end*(w/2-.69),0,2.81),.147)
     for k in [.15,.291,.431]:
      box('rafter',end*(w/2-k),0,2.78-(.62-k)*.5,.04,.089,.62-k)
    if j%3!=0:
     with at(0,0,0,180):balustrade_curve(w-.145,0,1,True)
  upturned_roof(0,0,h+3.56,r,1.74 if tiers>1 else 2.02,n,inside if tiers>1 else 0,tiers==1)
  if tiers>1:
   cyl('walnut',0,0,h+4.88,inside-.06,1.57,n=n)
   for u,v in loop(inside):
    cyl('rafter',u,v,h+5.16,.112,1.47,n=10)
    bracket(u,v,h+6.08)
   for j in range(n):
    with at(0,0,h,j*360/n),at(0,-inside*cos(pi/n)):
     width=inside*2*sin(pi/n)
     box('walnut',0,0,5.96,width+.03,.22,1.16)
     box('shade',0,-.132,5.94,width-.36,.058,.83)
     for xx in points(-width/2+.26,width/2-.26,9):box('rafter',xx,-.194,5.98,.048,.064,.84)
     for zz in [5.67,5.94,6.19]:box('rafter',0,-.196,zz,width-.42,.08,.043)
   upturned_roof(0,0,h+6.42,r*.872,2.35,n,0,True)
  for a in [0,180]:
   with at(0,0,h,a):plaque(label[:2],0,-rc*cos(pi/n)-.18,3.01,1.45,.472,'walnut','gold2',True)
def galleryroof(length,z):
 for s in [-1,1]:
  def p(x,t,h=0):return (x,2.28*t*s,z+1.12*(1-t)**1.52+h)
  for j in range(7):
   a=j/7;b=(j+1)/7
   tri0=[p(-length/2,a),p(length/2,a),p(length/2,b),p(-length/2,b)]
   face('tile3',*(tri0 if s>0 else tri0[::-1]))
  for j,u in enumerate(points(-length*.5,length*.5,round(length/.206)+1)):
   path3('ridge',[p(u,t,.046) for t in points(0,1,8)],.061,n=6)
   rod('ridge',p(u,1,.027),p(u,.968,.027),.084,n=8)
   if j%2==0:beamline('walnut',[p(u,t,-.135)for t in points(0,1,6)],.103,.137)
  box('rafter',0,2.13*s,z-.172,length,.21,.263)
 box('tile3',0,0,z+1.133,length+.32,.303,.22)
 rod('ridge',(-length*.5-.16,0,z+1.255),(length*.5+.16,0,z+1.255),.123,n=9)
def moon_wall(w,side,j):
 # patterned round opening and tiled stone trim
 with at(0,side*1.403,0,180 if side>0 else 0):
  frame=rect(-w/2,.0,w/2,2.96)
  a=Point(0,1.524).buffer(.844,quad_segs=24)
  if j%2:
   outer=rect(-.89,.67,.89,2.35);inner=rect(-.768,.792,.768,2.228)
  else:outer=a.buffer(.159);inner=a
  profile('paper',frame.difference(inner),-.092,.18)
  profile('granodk' if not j%2 else 'rafter',outer.difference(inner),-.189,.38)
  if j%2:
   for u in range(-3,4):
    l=LineString([(-1.22,-.19+u*.5),(1.22,3.21+u*.5)]).intersection(inner)
    if not l.is_empty:
     (ax,az),(bx,bz)=list(l.coords)
     beam('rafter',(ax,0,az),(bx,0,bz),.051)
     beam('rafter',(-ax,0,az),(-bx,0,bz),.051)
  else:
   for u in [-1,1]:
    box('walnut',u*1.39,-.101,1.46,.366,.06,1.58)
    box('ivory',u*1.39,-.142,1.46,.31,.03,1.49)
  box('grano3',0,0,.18,w,.31,.37)
def gallery(label,x,y,l,rot=0,pieces=6,h=.804):
 with mesh(label,x,y,h,rot):
  base('grano3',0,0,-.364,l+.18,3.64,.29)
  base('pathstone',0,0,-.075,l+.08,3.58,.079)
  for j,u in enumerate(points(-l/2,l/2,pieces+1)):
   for s in (-1,1):
    cyl('grano3',u,1.37*s,-h,.191,h+.21,8)
    cyl('rafter',u,1.37*s,.164,.129,3.266,10,.116)
    bracket(u,1.37*s,2.784)
   box('rafter',u,0,3.066,.196,3.93,.29)
   for s in (-1,1):
    beam('rafter',(u,0,4.11),(u,1.83*s,3.16),.14)
    beam('walnut',(u,0,4.11),(u,0,3.28),.18)
  for j,u in enumerate(centers(-l/2,l/2,pieces)):
   width=l/pieces
   with at(u,0,0):
    for s in (-1,1):
     box('rafter',0,s*1.392,3.038,width+.07,.24,.342)
     box('paper',0,s*1.389,2.846,width-.4,.098,.183)
     if (j in (1,2,pieces-1) and s<0) or (j==pieces-2 and s>0):moon_wall(width,s,j)
     elif not (s>0 and j==1 or j==pieces-1 and s<0):
      with at(0,s*1.42):balustrade_curve(width-.191,0,s)
  galleryroof(l+.91,3.281)
  for u in centers(-l*.5,l*.5,pieces):
   area_light(u,0,2.82,63,2.05,(1,.886,.732),label='廊下反射光')
def miniature_jet(x,y,z,scale=1):
 with at(x,y,z):
  cyl('rock3',0,0,0,.287,.15,n=12)
  cyl('chrom',0,0,0,.069,.39,n=10)
  for i in range(19):
   angle=2*pi*i/19;L=scale*R.uniform(1.51,2.35)
   with at(0,0,0,degrees(angle)):
    ps=[(t*L,0,.3*(1-t)+scale*(1-(2*t-1)**2)*.97)for t in points(0,1,12)]
    path3('clear',ps,.019,n=5)
    for n in range(5):
     t=R.uniform(.6,.99)
     sphere('skylight',t*L,R.uniform(-.059,.057),.31*(1-t)+scale*(1-(2*t-1)**2)*R.uniform(.82,1.19),.022,.023,.034,5,3)
  for r in [1.93,2.55,2.81]:marking('pools',0,0,r*scale,.021,.022)
def willow(x,y,z):
 with mesh('曦园｜垂柳',x,y,z):
  rod('bark3',(0,0,0),(.26,0,4.49),.247,.142,9)
  cyl('ivory',0,0,.099,.264,1.13,n=9)
  for i in range(15):
   with at(.227,0,3.74,137.5*i):
    a=R.uniform(2.,5.15);b=R.uniform(2.25,5.5)
    path3('bark3',[(0,0,0),(.56,0,b-.81),(a*.787,0,b),(a,0,b-.31)],.071)
    leafpack((a*.706,0,b+.18),(1.89,1.54,.81),1,273+i,521,.14)
    for j in range(11):
     p=(a+R.uniform(-1,1),R.uniform(-1.1,1.1),b+R.uniform(-.4,.23));height=R.uniform(2.22,min(b+3.42,6.3))
     dr=R.uniform(.036,.2)
     chain=[off(p,(sin(t*3.41)*.42+.08*cos(j),dr*t,-height*t))for t in points(0,1,12)]
     path3('leaf02',chain,.013,n=4)
     for k in range(40):
      t=k/40
      u,v,w=off(p,(sin(t*3.41)*.42+.08*cos(j),dr*t,-height*t))
      tri('leaf1'+str(R.randrange(1,5)),(u-.032,v,w),(u+.031,v+.036,w),(u+.12*sin(k*2.4),v+.149*cos(k*2.39),w-.28))
def gardens():
 group('14 曦园与墨池')
 eastern_arch()
 # North garden. The gallery follows the southern edge of the pond between dorms and Gezhi.
 cx=-231.19;cy=98.81
 outline=[(-19,-2),(-17,-6),(-8,-7),(9,-6),(16,-5),(19,-2.14),(20.86,2.489),(18.021,5.764),(14.122,5.966),(7,6.26),(-2,5.86),(-9,7.5),(-18,6.33)]
 with mesh('曦园｜池岸、喷泉与石汀步',cx,cy):
  ring=Polygon(spline(outline,6,True)).buffer(0)
  poly('rock',ring.buffer(.44),.098,.103)
  poly('water',ring,.127)
  for i in range(132):
   p=ring.exterior.interpolate(i/132.,normalized=True)
   if not (14.271<=p.x<=17.512) and (p.y>2.6 or p.x>14 or p.x< -17):
    sphere('rock' if i%2 else 'rock2',p.x,p.y,.156,R.uniform(.21,.77),R.uniform(.37,.76),R.uniform(.26,.78),n=7,l=4,jitter=.24,rnd=R,sm=False)
  miniature_jet(-6.63,.32,.146,1.09)
  for i in range(8):
   x=-14.41;y=-1.39+i*.931
   box('stepDark',x,y,.326,1.187,.646,.58)
   box('grano',x,y,.647,1.23,.677,.07)
  for i in range(6):
   x=-14.41+i*.927
   box('stepDark',x,-1.39,.323,.689,.829,.587)
   box('grano',x,-1.39,.647,.755,.887,.076)
  base('grano3',-9.16,-2.31,.161,5.45,3.67,.54)
  base('step',-9.16,-2.31,.685,5.59,3.78,.1)
  for s in [-1,1]:
   for yy in [-3.35,-1.92,-.71]:base('grano',-9.16+2.44*s,yy,.761,.288,.303,.57)
   box('grano3',-9.16+2.44*s,-2.12,1.371,.409,3.51,.147)
  box('grano3',-9.16,-.534,1.377,5.51,.462,.164)
  for u in points(-11.6,-6.72,5):box('grano',u,-.558,1.065,.291,.317,.615)
  for j in range(62):
   x=R.uniform(-4.5,12.8);y=R.uniform(2.6,5.14)
   cyl('lily',x,y,.14,R.uniform(.13,.36),.024,n=9)
   if R.random()<.11:
    for k in range(7):
     sphere('pink2',x+.084*cos(tau*k/7),y+.084*sin(tau*k/7),.186,.072,.062,.081,n=5,l=3)
  for x in [-12.7,-2.53,5.33,9.61]:
   for i in range(55):
    ax=R.uniform(-.73,.73)+x;ay=R.uniform(4.67,5.97)
    tri('leaf1'+str(R.randrange(1,5)),(ax-.056,ay,.133),(ax+.05,ay+.06,.134),(ax+R.uniform(-.49,.47),ay+R.uniform(-.31,.32),R.uniform(.42,1.19)))
  # Access bridges are independent of the hall.
  for xx in [-17,15.81]:
   with at(xx,-7.96,.052):stairs(0,-1.63,0,2.23,1.76,.75,5)
  area_light(-2.16,1,10,1560,9,(.87,.94,1),label='曦园天光')
 gallery('曦园｜临水游廊',cx-.4,cy-5.51,27.55,0,7)
 pavilion('曦园｜攒尖重檐亭',cx+15.82,cy-5.52,.803,8.47,2,6,90)
 pavilion('水榭｜方亭',cx-17.32,cy-4.66,.815,8.65,1,4,0)
 gallery('曦园｜折廊',cx-17.29,cy+.69,7.6,90,2)
 willow(cx+10.63,cy+5.84,.09)
 for i in range(11):
  if i in (9,10):continue
  tree(cx-19+i*3.69,cy+8.85+R.uniform(-1.4,1.12),R.uniform(7.21,12.66),R.uniform(2.39,4.32),'香樟',.05,hero=i%3==0)
 for i in range(12):
  x=cx-20+i*3.7
  if i not in [1,10]:tree(x,cy-8.019,9.32+R.random()*5.28,3.64,'乔木',.045)
 for i in range(26):bush(cx+R.uniform(-19,19),cy+R.uniform(6.27,8.0),R.uniform(.6,1.5),R.uniform(.91,1.62),R.choice(['深绿','杜鹃','黄杨']))
 for s in [-1,1]:
  for yy in ([-6.22,-1.39,3.48,7.25] if s<0 else [-6.281,9.017]):tree(cx+s*21.33,cy+yy,11.24,4.33,'乔木',.061,hero=True)
 cam('27 曦园水榭',(cx-15.59,cy+2,2.14),(cx+9.54,cy-3.4,3.32),32)
 cam('28 曦园长廊',(cx+10.44,cy-5.31,2.57),(cx-14,cy-5.32,2.35),24)
 cam('29 曦园重檐亭',(cx+.15,cy+3.4,2.38),(cx+14.67,cy-5.36,4.63),28)
 area_light(cx+8.94,cy+1.25,6.5,1240,6.1,(.86,.94,1.),(1,-.9,-.22),'水面反光')
 area_light(cx-14.89,cy+2,6.63,713,5.45,(.85,.95,1.),(-.21,-1,-.6),'天光反射')
 # South pond, path and small pavilion on the hand-drawn visitor map.
 x0=-249.7;y0=-72.89
 with mesh('墨池｜曲岸与环池步道',x0,y0):
  outline=[(-13,-9),(0,-11),(8,-7),(12,-4.3),(14,2),(9.1,7.41),(4,10.53),(-6,10.3),(-14,2.8),(-11,-2)]
  pool=Polygon(spline(outline,8,True)).buffer(0)
  poly('pathstone',pool.buffer(4.74).difference(pool.buffer(2.67)),.081)
  poly('rock2',pool.buffer(.69),.068)
  poly('water',pool,.103)
  for i in range(106):
   p=pool.exterior.interpolate(i/106,normalized=True)
   py=p.y
   if p.x< -5.9 and 4.11<py<8.21:py=4.11 if py<6.08 else 8.21
   sphere(R.choice(['rock','rock2','rock3']),p.x,py,.116,.68,.69,R.uniform(.31,1.03),7,4,False,.213,R)
  for i in range(28):
   x=R.uniform(-10,7);y=R.uniform(-6.4,6.31)
   cyl('lily',x,y,.13,R.uniform(.17,.41),.033,n=10)
  for j in range(5):
   with at(0,0,0,j*72):
    beam('grano',(-.172,-.23,.08),(1.21,-.08,.35),.44,.18)
  miniature_jet(.31,.17,.116,.92)
  for i in range(38):
   a=i*tau/38;r=R.uniform(1,1.14)
   xx=19.43*cos(a)*r;yy=16.47*sin(a)
   if xx< -13.3 and yy>0 or abs(xx+1.65)<4 and yy>0:continue
   tree(x0+xx,y0+yy,R.uniform(8.51,13.86),R.uniform(2.93,4.42),'香樟' if i%2 else '乔木',.05)
   bush(x0+xx*.884,y0+yy*.862,1.39,1.29,'黄杨')
 yunting()
 cam('30 墨池',(-237.05,-80.11,1.91),(-255.3,-66.84,2.55),33)

def yunting():
 # FPV sequence 6240–6480 and walkthrough 3660–5100. The arch looks toward
 # the wooden footbridge and the open side of the MoChi academy at the west.
 x0,y0=-251.43,-66.81
 with mesh('云亭｜临水红砖方亭与双层拱券',x0,y0,.56):
  base('grano3',0,0,-.547,9.97,9.36,.424)
  box('ivorypath',0,0,-.08,10.17,9.61,.163)
  for a in [0,90,180,270]:
   with at(0,0,0,a):
    arch=[(u,2.84+.62*(1-(u/2.206)**2)) for u in points(-2.206,2.206,32)]
    profile('red',arch+[(2.206,4.18),(-2.206,4.18)],-3.54,.53)
    for j in range(2):
     curve=[(x,-3.571-j*.057,z+.054+j*.147) for x,z in arch]
     beamline('red3' if j==0 else 'red2',curve,.091,.164)
    box('deep',0,-3.607,3.877,5.82,.151,.054)
    box('red3',0,-3.627,4.111,7.18,.217,.084)
    for s in (-1,1):
     box('red',2.88*s,-3.256,2.08,1.36,.58,4.16)
     if a in (0,90):
      box('wood',s*2.7,-3.599,1.931,.369,.109,3.09)
      text3('审是迁善' if s==1 else '模范群伦',s*2.7,-3.662,1.945,.244,'gold2','楷',1.93,.017,vertical=True)
    text3('雲亭',0,-3.726,3.863,.437,'gold2','书',1.28,.04,rtl=True)
    # Deep, chamfered brick piers with recessed picture panels.
    with at(2.82,-2.82,0,-135):
     box('red2',0,.18,2.08,1.99,.628,4.18)
     box('mahogany',0,-.164,2.03,1.67,.109,3.18)
     box('grano2',0,-.239,2.04,1.56,.063,3.03)
     box('walnut',0,-.28,2.107,.716,.067,.911)
     box('paper',0,-.324,2.106,.616,.048,.821)
     for i in range(6):
      box('rock2',i*.072-.184,-.364,2.059+.14*sin(i*.72),.018,.013,.347+.073*cos(i))
     for k in range(6):
      box('wood',0,-.681+k*.069,.449,1.512,.058,.061)
     for r in range(6):box('wood',0,-.348+r*.018,.501+r*.076,1.512,.053,.063)
     for u in [-.618,.618]:
      beam('iron',(u,-.62,.025),(u,-.54,.462),.071)
      beam('iron',(u,-.38,.021),(u,-.256,.934),.061)
      beam('iron',(u,-.702,.432),(u,-.317,.413),.059)
    box('pale',0,-3.816,4.281,8.16,.416,.326)
    box('pale',0,-3.81,5.619,10.66,.513,.37)
    base('grano',3.813,-3.811,0,.496,.505,5.621)
    base('red',3.374,-3.42,0,.321,.413,4.28)
  # A square shallow hip, timber soffit and cruciform light-coloured beams
  hip(0,0,11.43,11.43,6.01,1.66,'tile')
  box('wood',0,0,5.592,10.81,10.81,.084)
  for a in [0,90]:
   with at(deg=a):
    for x in [-3.79,-1.31,1.31,3.79]:box('ivory',x,0,5.482,.27,10.89,.242)
    for x in [-4,-2,0,2,4]:box('grano',x,0,.008,.012,9.41,.012)
  box('cc',0,0,5.91,7.23,7.23,.146)
  for x in [-2.34,2.34]:area_light(x,0,5.26,184,3.16,label='方亭散射光')
  area_light(6.68,-1.24,3.68,410,4.11,(1,.92,.81),(-1,.26,-.35),'池面日光')
 with mesh('云亭｜墨池木桥、垂链和曲径',x0,y0):
  box('walnut',-11.29,0,.359,12.51,2.48,.164)
  for u in centers(-17.57,-5.013,72):box('wood' if int(u*374)%3 else 'oak',u,0,.494,.168,2.344,.109)
  for s in [-1,1]:
   box('grano',-11.28,s*1.173,.439,12.61,.207,.247)
   xs=points(-17.48,-5.146,7)
   for j,u in enumerate(xs):
    box('iron',u,s*1.162,1.027,.137,.137,1.06)
    box('ironLight',u,s*1.162,1.542,.177,.177,.104)
    if j in [0,3,6]:base('grano3',u,1.113*s,-.134,.328,.348,.5)
    if j>0:
     for z in [1.13,1.482]:
      ps=[(lerp(xs[j-1],u,t),s*1.151,z-.175*sin(t*pi)) for t in points(0,1,14)]
      path3('fence',ps,.013,5)
      for k,p in enumerate(ps[1:-1]):
       if k%3==0:sphere('iron',*p,.034,.021,.022,5,3)
  with at(-18.82,0,0,-90):stairs(0,0,.067,2.621,1.33,.483,3)
  ribbon('brickwalk',[(-18.6,0),(-22.34,.08),(-26.46,2.12),(-32.1,5.66)],3.21,.068,.058)
  box('grano',0,8.63,.334,3.59,8.03,.463)
  for s in [-1,1]:
   for u in [5.1,8.81,12.36]:base('pale',s*1.62,u,.52,.27,.27,3.82)
   box('pale',s*1.62,8.72,4.39,.32,7.91,.33)
   rail((s*1.721,4.956,.573),(s*1.721,12.54,.573),1.01,1.92,'silver',.046,nbar=3)
  box('ivory',0,8.76,4.574,3.85,8.08,.277)
  with at(0,14.09,.0,180):stairs(0,0,.054,3.57,1.51,.512,4)
  # Stone edge and koi swimming at the surface
  for j in range(36):
   u=R.uniform(-5.33,8.96);v=R.uniform(-12.71,-5.42)
   with at(u,v,.114,R.uniform(-180,180)):
    col=R.choice(['flag','scarlet','scarlet','paper','gold'])
    sphere(col,0,0,.008,.181,.054,.031,8,4)
    if j%2:sphere('paper',.062,0,.015,.062,.052,.026,7,4)
    tri(col,(.132,0,.006),(.266,-.058,.008),(.231,.065,.002))
    if j%4==0:marking('pools',0,0,.311,.124,.012,26)
  for j in range(12):
   for s in [-1,1]:
    x=R.uniform(-23.1,-17.98);y=s*R.uniform(2.08,4.182)
    leafpack((x,y,.585),(.68,.55,.544),j%3,j*453+2,160,.132)
 cam('50 云亭拱洞',(x0+14.47,y0-3.04,1.932),(x0-.69,y0+.16,3.732),23.49)
 for x,y in [(-272.38,-69.87),(-269.43,-58.92),(-278.28,-70.72),(-277.6,-55.08)]:
  tree(x,y,9.08,2.462,'香樟',.055,False,True)
  bush(x+.41,y,1.17,.921,'绿篱',.039)
 cam('70 云亭木桥',(x0-.716,y0+.051,2.086),(x0-19.22,y0+.132,2.59),21.4)


def eastern_arch():
 # Small arched crossing visible beyond the bench from the door forecourt.
 x=-215.35;y=100.268
 with mesh('曦园东岸｜小石拱桥、券洞和望柱',x,y,0,90):
  def upper(u):return .83+1.077*(1-(u/4.077)**2)-.128*u/4.077
  def intrados(u):return .121+1.395*sqrt(max(0,1-(u/3.223)**2))
  outline=[(u,upper(u)) for u in points(-4.121,4.121,29)]+[(4.121,.022),(3.223,.022)]+[(u,intrados(u)) for u in points(3.223,-3.223,39)]+[(-3.223,.022),(-4.121,.022)]
  profile('grano2',outline,-1.209,2.418)
  for i in range(24):
   a,b=lerp(-4.166,4.166,i/24),lerp(-4.166,4.166,(i+1)/24)
   h=max(upper(a),upper(b))
   box('step',(a+b)/2,0,h-.048,b-a,2.411,.177)
   box('grano2',(a+b)*.5,0,h+.051,b-a-.008,2.424,.056)
  for s in (-1,1):
   q=s*1.128
   for a,b in zip(points(-4.037,4.037,9),points(-4.037,4.037,9)[1:]):
    for z0,h,w in [(.199,.186,.239),(.554,.44,.112),(.839,.129,.217)]:
     beam('grano2' if h<.25 else 'ivory',(a,q,upper(a)+z0),(b,q,upper(b)+z0),w,h)
    for u in centers(a,b,4):
     beam('stepLight',(u,q+s*.061,upper(u)+.42),(u,q+s*.061,upper(u)+.646),.041)
   for u in points(-4.037,4.037,9):
    h=upper(u)
    box('grano2',u,q,h+.581,.244,.246,1.061)
    box('stepLight',u,q,h+.971,.308,.292,.118)
    sphere('grano2',u,q,h+1.189,.137,.127,.18,10,6)
   # The arch ring follows the soffit exactly.
   for j in range(36):
    u,v=pi*j/36,pi*(j+.982)/36
    def a(t,r):return (cos(t)*(3.223+.215*r),s*1.219,.121+sin(t)*(1.395+.211*r))
    quad('stepLight',a(u,0),a(v,0),a(v,1),a(u,1))
   p=[(u,q+s*.102,upper(u)-.13)for u in points(-4.098,4.098,26)]
   beamline('ivory',p,.121,.101)
   if s>0:
    with at(5.606,0,.086,90):stairs(0,0,0,2.596,1.489,.696,4,'step')
   else:
    box('grano2',-3.743,0,.507,.981,2.589,.892)
 with mesh('曦园东岸｜红木长凳、铺路石与岸边花木',-209.959,101.539):
  for j in range(5):
   box('dormbench',j*.116-.232,0,.608,.107,9.793,.103)
  for u in points(-4.667,4.667,7):
   box('grano',0,u,.319,.442,.263,.482)
   box('rafter',0,u,.548,.626,.182,.079)
  box('grano2',.294,0,.148,.169,9.919,.182)
  for i in range(8):
   box('stepDark',-.133,5.264+i*.423,.107,.88,.402,.129)
  for i in range(31):
   yy=R.choice([-1,1])*R.uniform(2.656,6.744)
   u=R.uniform(-3.079,-.362)
   bush(-209.959+u,101.539+yy,R.uniform(.516,1.131),R.uniform(.716,1.586),R.choice(['黄杨','深绿','杜鹃']),.095)
  for i in range(6):
   tree(-210.961-i*.393,101.472+(-1)**i*(4.431+.436*i),R.uniform(7.9,12.6),3.259,'香樟',.119)
  area_light(-2.483,-.153,5.54,556,4.944,(1,.947,.88),(-1,-.08,-.795),'桥面反射')
 cam('90 曦园东岸小拱桥',(-202.167,102.912,1.612),(-214.971,100.534,1.793),30.81)
