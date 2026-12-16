"""Field geometry and painted lines, with the centre circle as the metric origin."""
from bays import *
from flora import tree,bush,hedge
def line(x0,y0,x1,y1,z,w=.082,mat='white'):
 dx=x1-x0;dy=y1-y0;d=hypot(dx,dy)
 if d<.001:return
 a=w*dy/(2*d);b=-w*dx/(2*d)
 quad(mat,(x0+a,y0+b,z),(x1+a,y1+b,z),(x1-a,y1-b,z),(x0-a,y0-b,z))
def outline(x0,y0,x1,y1,z,w=.082,mat='white'):
 for a in (x0,x1):line(a,y0,a,y1,z,w,mat)
 for b in (y0,y1):line(x0,b,x1,b,z+.001,w,mat)
def stadium(r,M=42.195):
 return arc(0,M,r,0,180,84)+arc(0,-M,r,180,360,84)
def goal():
 with mesh('球门与球网',asset=True):
  for s in [-1,1]:
   x=s*3.66
   rod('white',(x,0,0),(x,0,2.44),.061,n=8)
   beam('white',(x,1.8,0),(x,1.25,2.44),.069)
   beam('white',(x,0,2.44),(x,1.25,2.44),.066)
   beam('white',(x,0,.04),(x,1.8,.04),.057)
  rod('white',(-3.70,0,2.44),(3.70,0,2.44),.059,n=8)
  for a in points(-3.66,3.66,52):
   beam('net',(a,.03,2.44),(a,1.24,2.44),.011)
   beam('net',(a,1.25,2.44),(a,1.8,.02),.011)
  for z in points(.05,2.44,16):
   y=1.8-.55*z/2.44
   beam('net',(-3.66,y,z),(3.66,y,z),.012)
   for x in [-3.66,3.66]:beam('net',(x,.023,z),(x,y,z),.011)
def basketball_lines(z,cl='white',filled=True,interior=False):
 w=.069
 if filled:
  slab('court',-7.48,-14,7.48,14,z-.008)
  cyl('court3',0,0,z-.006,1.8,.001,n=32)
 outline(-7.5,-14,7.5,14,z,w,cl)
 marking(cl,0,0,1.8,z,w,n=36)
 line(-7.5,0,7.5,0,z+.001,w,cl)
 for a in [0,180]:
  with at(0,0,0,a):
   if filled:slab('court3',-2.45,8.22,2.45,14,z-.005)
   outline(-2.45,8.21,2.45,14,z+.001,w,cl)
   marking(cl,0,8.21,1.8,z+.003,w,36,180,360)
   marking(cl,0,12.425,6.75,z,w,48,193.92,346.08)
   for s in (-1,1):line(s*6.55,14,s*6.55,10.82,z,w,cl)
   marking(cl,0,12.425,1.25,z,w,24,180,360)
   for x in [-2.53,2.53]:
    for y in [9.35,10.2,11.12,12.24]:
     line(x-.123,y,x+.123,y,z+.001,.044,cl)
def hoop():
 with mesh('篮球架｜斜撑、篮板与网',asset=True):
  box('paintgreen',0,.84,.192,1.25,1.75,.384)
  box('iron',0,1,.31,1.32,.67,.172)
  for x in [-.308,.308]:
   beam('paintgreen',(x,.51,.26),(x,.43,2.66),.121)
   beam('paintgreen',(x,.415,2.58),(x,-1.19,3.36),.145)
   beam('paintgreen',(x,.56,.52),(x,1.41,.41),.087)
   beam('silver',(x,1.43,.41),(x,.39,1.99),.063)
   beam('paintgreen',(x,.44,1.76),(x,-.52,3.),.07)
  box('board',0,-1.18,3.473,1.82,.093,1.084)
  for w,h,z,k in [(1.826,1.09,3.476,'paintgreen'),(.59,.455,3.282,'white')]:
   for s in [-1,1]:
    box(k,0,-1.24,z+s*h/2,w,.047,.046)
    box(k,s*w/2,-1.24,z,.047,.046,h)
  box('rim',0,-1.305,3.05,.196,.2,.062)
  path3('rim',[(x,y,3.05) for x,y in arc(0,-1.585,.232,n=18)],.019,n=5)
  for a in range(10):
   t=tau*a/10
   for d in [-.37,.37]:beam('net',(.224*cos(t),-1.585+.224*sin(t),3.04),(.15*cos(t+d),-1.585+.15*sin(t+d),2.69),.011)
def meshfence(a,b,h=3.8,meshstep=.178):
 n=ceil(norm(sub(b,a))/3.1)
 for u in points(0,1,n+1):
  p=mix3(a,b,u);rod('fence',p,off(p,(0,0,h+.08)),.055,n=7)
 for z in [0.08,h*.56,h]:
  beam('fence',off(a,(0,0,z)),off(b,(0,0,z)),.055)
 for u in centers(0,1,round(norm(sub(b,a))/meshstep)):
  p=mix3(a,b,u);beam('fence',p,off(p,(0,0,h)),.01)
 for z in points(.23,h,round(h/meshstep)):
  beam('fence',off(a,(0,0,z)),off(b,(0,0,z)),.009)
def racquet(x,y,z,kind='volley'):
 tennis=kind=='tennis';bad=kind=='bad'
 w,l,h=((10.97,23.77,1.07) if tennis else (6.1,13.4,1.55) if bad else (9,18,2.43))
 with at(x,y,z):
  if tennis or bad:slab('court2',-w/2,-l/2,w/2,l/2,.003)
  outline(-w/2,-l/2,w/2,l/2,.01,.068)
  line(-w/2,0,w/2,0,.01,.068)
  for s in [-1,1]:
   if tennis or bad:
    offx=1.37 if tennis else .46
    line(s*(w/2-offx),-l/2,s*(w/2-offx),l/2,.012,.065)
    ys=6.4 if tennis else 1.98
    line(-w/2,s*ys,w/2,s*ys,.011,.067)
    line(0,s*ys,0,0 if tennis else s*l/2,.011,.067)
   else:line(-w/2,3*s,w/2,3*s,.01,.06)
   cyl('white' if not tennis else 'paintgreen',s*(w/2+.43),0,.01,.047,h+.03,n=7)
  beam('white',(-w/2-.43,0,h),(w/2+.43,0,h),.055)
  for xx in points(-w/2-.39,w/2+.39,round(w/.185)):beam('fence',(xx,0,h),(xx,0,h-.79),.011)
  for v in range(6):beam('net' if v>4 else 'fence',(-w/2-.41,0,h-v*.16),(w/2+.41,0,h-v*.16),.011)
def athletics():
 group('08 田径场与球场')
 goal();hoop()
 with mesh('田径场｜六道弯道与百米直道'):
  turf=Polygon(stadium(44.1));bounds=turf.union(rect(29,-76,53.8,79))
  poly('track',bounds,.102,.131)
  outline(36.54,-66.4,46.3,48.55,.122,.075,'lane')
  for i in range(9):
   line(36.54+1.22*i,-66.42,36.54+1.22*i,48.52,.124,.073,'lane')
   for t in (-64,-54,-34,-14,6,26,46):
    line(36.5+1.22*i-.12,t,36.54+1.22*i+.12,t,.126,.054)
  for i in range(7):
   radius=36.53+1.22*i
   sheet('lane',stadium(radius),.075,.119,True)
   a=2*pi*(1.22*i)/radius
   line(-cos(a)*(radius-1.22),42.195+sin(a)*(radius-1.22),-cos(a)*radius,42.195+sin(a)*radius,.131,.078)
  for a in (0,180):
   with at(deg=a):
    for i in range(3):racquet(-10.44+i*10.44,66.14,.118)
    for i in [0,1]:
     box('white',0,54.35+i*1.39,.131,40.5,.06,.024)
 with mesh('足球场｜双色草坪、球门和罚球线'):
  field=rect(-36.39,-53,36.39,53).intersection(Polygon(stadium(36.44)))
  for j in range(26):
   y=-53+j*106/26
   poly('turf1' if j%2 else 'turf2',field.intersection(rect(-37,y,37,y+106/26)),.131)
  outline(-34,-50.73,34,50.73,.149,.129)
  line(-34,0,34,0,.148,.128)
  marking('white',0,0,9.15,.149,.132,n=84)
  cyl('wht',0,0,.146,.17,.004,16)
  for a in [0,180]:
   with at(0,0,0,a):
    for w,d in [(20.16,16.5),(9.16,5.5)]:outline(-w,50.73-d,w,50.73,.15,.121)
    marking('white',0,39.73,9.15,.148,.12,40,217,323)
    cyl('white',0,39.73,.15,.15,.005)
    marking('white',34,50.73,1.,.15,.124,14,180,270)
    marking('white',-34,50.73,1.,.15,.124,14,270,360)
 for y in [50.74,-50.74]:put('球门与球网',0,y,.136,0 if y>0 else 180)
 with mesh('主席台与分段露天看台',50.6,.0,0,-90):
  base('red2',0,0,.05,28.6,6.11,1.62)
  box('grano',0,0,1.709,28.96,6.24,.13)
  base('red',0,2.07,1.76,28.56,.49,2.38)
  text3('我锻炼  我健康  我快乐',0,1.812,3.01,1.21,'ivory','黑',pitch=1.15,d=.1)
  for x in points(-13.91,13.91,5):cyl('pale',x,.76,1.73,.137,5.65)
  for y in [-3.75,3.14]:
   beam('ironLight',(-15.22,y,7.26),(15.22,y,7.26),.139)
   ps=points(-15.1,15.1,13)
   for i in range(len(ps)-1):
    beam('pale',(ps[i],y,7.34 if i%2==0 else 7.95),(ps[i+1],y,7.95 if i%2==0 else 7.34),.092)
  box('cc2',0,-.32,7.36,30.4,6.97,.13)
  box('rooflight',0,-.32,7.45,30.33,6.91,.04)
  for s in [-1,1]:
   for j in range(5):
    x=s*(14.45+10.2*j+4.86)
    for k in range(5):
     base('red2',x,-2.87+k*.78,.07,9.85,.78,(k+1)*.34)
     box('step',x,-2.87+k*.78,.07+(k+1)*.34,9.9,.81,.063)
    rail((x-4.91,.58,1.88),(x+4.91,.58,1.88),1.11,1.73,'chrom',nbar=4)
   stairs(s*15.09,-3.72,.09,1.71,3.44,1.67,10)
   for x in [4.45,11.42]:
    box('shade',s*x,-3.085,.91,1.78,.109,.81)
    for u in range(6):box('ironLight',s*x,-3.147,.61+.11*u,1.81,.074,.034)
   for u in range(3):pot(s*14.69,-3+u*.8,.18+u*.34,.48,'hedge')
 with mesh('篮球场｜八片绿蓝半透丙烯酸地坪'):
  a=rect(-111.45,-30.37,-50.65,69.39).difference(rect(-69.12,-31,-50,10.87))
  poly('court4',a,.115,.113)
  for j,x in enumerate([-98.44,-79.75,-61.16]):
   for i,y in enumerate([-12.7,19.16,50.91]):
    if j==2 and i==0:continue
    with at(x,y,.12):
     slab('court2',-8.05,-14.75,8.05,14.75,.01)
     basketball_lines(.027)
  for x in [-109.78,-49.5]:
   for y in [-14,23,57]:
    if x>-60 and y<0:continue
    cyl('iron',x,y,.12,.073,7.61,n=8)
    for a in (-1,1):box('lamp',x,y+a*.32,7.72,.42,.51,.13)
 for j,x in enumerate([-98.44,-79.75,-61.16]):
  for i,y in enumerate([-12.7,19.16,50.91]):
   if (j,i)==(2,0):continue
   put('篮球架｜斜撑、篮板与网',x,y+14,.158)
   put('篮球架｜斜撑、篮板与网',x,y-14,.158,180)
 with mesh('升旗台｜花岗岩台阶与旗杆'):
  base('grano',-54.29,0,.03,4.56,6.04,1.21)
  with at(-48.37,0,.103,90):stairs(0,0,0,4.3,3.74,1.12,8)
  base('grano2',-54.23,0,1.231,4.71,6.18,.15)
  cyl('silver',-54.6,0,1.38,.128,16.1,12,top=.072)
  sphere('gold',-54.6,0,17.51,.134)
  for i in range(14):
   u=i/14;v=u+1/14
   def pt(t,top):return (-54.49+2.64*t,.36*sin(t*8)*sqrt(t),17.32-.28*t+.07*sin(t*12)-1.76*(1-top))
   quad('flag',pt(u,0),pt(v,0),pt(v,1),pt(u,1))
  # Five stars applied to a gently curved cloth.
  for x,y,r in [(.43,.43,.25),(.89,.168,.086),(1.044,.336,.086),(1.05,.583,.086),(.855,.771,.086)]:
   for i in range(5):
    tt=[tau*i/5,tau*i/5+4*pi/5,tau*i/5+8*pi/5]
    def fv(t):return off(pt((x+r*sin(t))/2.64,1-(y-r*cos(t))/1.76),(0,-.015,0))
    tri('yellow',*[fv(t)for t in tt])
 with mesh('网球、羽毛球与乒乓球区'):
  wall('court3',-40.4,88.28,.055,23.8,115.12,.105)
  racquet(-30.12,102.26,.12,'tennis')
  for a,b in [((-40,87.86,.11),(-40,117,.11)),((-20.14,87.86,.1),(-20.14,117,.1)),((-40,87.86,.1),(-20.14,87.86,.1)),((-40,117,.1),(-20.14,117,.1))]:
   meshfence(a,b,h=4.59,meshstep=.207)
  for i in range(3):racquet(-4+i*8.35,100.58,.129,'bad')
  for i in [0,1]:
   for y in [92,98,104,110.5]:
    x=-16+5.72*i
    box('blue',x,y,.871,1.525,2.74,.063)
    outline(x-.74,y-1.35,x+.74,y+1.35,.907,.018)
    box('net',x,y,.989,1.687,.016,.151)
    for a in [-.6,.6]:
     for b in [-1.16,1.16]:box('fence',x+a,y+b,.48,.065,.065,.72)
  for u in range(15):
   xx=23.61+u*1.71
   cyl('schoolblue',xx,94,.07,.051,2.42,n=6)
   if u:
    for k in range(6):beam('yellow',(xx-1.71,94,.55+k*.33),(xx,94,.55+k*.33),.044)
 with mesh('运动场照明与立杆'):
  for s in [-1,1]:
   for y in (-54,54):
    x=51.8 if s==1 else -45.42
    cyl('silver',x,y,0,.196,16.3,n=9,top=.101)
    for v in [-.48,0,.48]:
     for j in range(2):
      box('ironLight',x,y+v,16.19+j*.51,.25,.451,.396)
      box('ivory',x-s*.142,y+v,16.19+j*.51,.057,.411,.366)
 cam('15 田径场看台',(-27.2,-42.7,2.12),(37.1,10,3.71),31)
 cam('16 篮球场',(-100.1,-26.56,2.01),(-71.6,49.82,3.72),33)


def gym():
 from gymnasium import hall,plaza,awards,lobby,arena,cameras_gym
 group('09 体育馆')
 X,Y=-71.24,106.8
 hall();plaza();awards();lobby();arena()
 with mesh('体育馆｜灰蓝金属折边屋顶和白色采光带',X,Y):
  # stepped cruciform hip, clear span across central auditorium
  ext=[(-19.2,-28.46),(19.2,-28.46),(19.2,-23.87),(24.79,-23.87),(24.79,23.87),(19.2,23.87),(19.2,28.46),(-19.2,28.46),(-19.2,23.87),(-24.79,23.87),(-24.79,-23.87),(-19.2,-23.87)]
  inner=sh.affinity.scale(Polygon(ext),.63,.67,origin=(0,0))
  for a,b,c,d in zip(ext,ext[1:]+ext[:1],list(inner.exterior.coords)[:-1],list(inner.exterior.coords)[1:]):
   quad('roofsteel',(*a,15.52),(*b,15.52),(*d,19.15),(*c,19.15))
   beam('ironLight',(*a,15.56),(*c,19.21),.161)
   beam('pale',(*a,15.34),(*b,15.34),.22,.36)
   beam('ironLight',(*a,15.14),(*b,15.14),.44,.108)
   beam('ironLight',(*a,14.98),(*b,14.98),.26,.086)
  poly('rooflight',inner,19.18,.15,'silver')
  for x in points(-11.87,11.87,6):
   for i in range(9):
    a=i/9;b=(i+1)/9
    def p(t,y):return (x-2.39+t*4.78,y,19.21+.48*sin(pi*t))
    quad('rooflight',p(a,-18.94),p(b,-18.94),p(b,18.94),p(a,18.94))
    for s in [-1,1]:beam('silver',p(a,s*18.82),p(b,s*18.82),.094)
   box('ironLight',x+2.38,0,19.25,.108,37.81,.11)
  for y in points(-18.51,18.51,10):
   for z in [14.66,16.21]:beam('pale',(-19.55,y,z),(19.55,y,z),.127)
   for j in range(20):
    x=-19.55+j*1.955
    beam('pale',(x,y,14.66 if j%2==0 else 16.21),(x+1.955,y,16.21 if j%2==0 else 14.66),.113)
   for x in [-12,-6,0,6,12]:box('lamp',x,y,14.48,1.54,.38,.089)
  for x in points(-18,18,9):beam('pale',(x,-22,14.76),(x,22,14.76),.125)
 cameras_gym()
