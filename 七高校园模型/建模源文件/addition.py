"""Library reading atrium, athletic training lawn and additional eye-level camera views."""
from bays import *
from flora import tree,bush,hedge,leafpack,cycad
from random import Random
R=Random(67510)
material('beech','CFA484',.54,0,'wood')
material('joinery','C59772',.54,0,'wood')
material('millwork','D6B393',.43,0,'wood')
material('offwhite','FFF2DB',.66,0,'stucco')
material('milky','E6F4F7',.15,.18,'clear')
material('oyster','CFC9C0',.26,.12)
material('fitness','338F49',.93,0,'turf')
material('post','173C68',.31,.39)
def reading():
 group('07 墨池图书馆')
 X,Y=-209.64,26.41
 with mesh('墨池｜下沉书厅与木质大阶梯',X,Y):
  # Approximate section behind the southern entrance. Independent of the reading court.
  box('beech',0,0,-3.551,19.56,10.2,.146)
  pit=rect(-7.63,-3.63,7.63,2.06)
  poly('ivorypath',rect(-10.06,-5.42,10.25,5.46).difference(pit),.166,.28,'beech')
  for s in [-1,1]:
   box('millwork',s*9.696,0,.032,.196,10.21,7.615)
   box('beech',0,s*5.006,-1.76,19.49,.2,3.71)
   box('ivory',0,s*5.029,2.036,19.49,.133,4.088)
   # Ground-floor gallery and stair guards
   for x in [-8.87,8.87]:
    box('oyster',x,s*3.735,2.19,.504,.486,4.06)
  for y in [-3.63,2.06]:
   box('milky',0,y,.706,15.27,.023,1.08)
   box('silver',0,y,1.25,15.27,.049,.044)
   for xx in points(-7.56,7.56,11):box('silver',xx,y,.724,.022,.034,1.1)
  for s in [-1,1]:
   box('ivory',s*5.121,2.38,-1.8,9.1,.65,3.78)
   box('beech',s*7.68,-2.034,-1.77,.13,3.2,3.66)
   box('milky',s*7.64,-2.048,.706,.024,3.147,1.072)
   box('silver',s*7.64,-2.057,1.246,.052,3.11,.042)
  # Full-width landing to two suspended flights.
  base('beech',0,-.018,-3.484,3.61,2.4,1.021)
  for j in range(6):
   z=-3.48+.17*(j+1)
   box('beech',0,-3.18+j*.349,(z-3.48)*.5,3.58,.352,z+3.48)
   box('millwork',0,-3.34+j*.349,z-.031,3.64,.053,.074)
  for s in [-1,1]:
   xstart=s*1.80;dx=s*(7.66-1.8)/17
   for j in range(17):
    xx=xstart+dx*(j+.5);z=-2.464+(j+1)*2.63/17
    box('beech',xx,.367,z-.113,.351,1.922,.224)
    box('millwork',xx,.367,z-.025,.357,1.928,.052)
   beam('joinery',(s*1.705,.58,-2.646),(s*7.72,.58,.03),.84,.216)
   # Individual, edge-polished glass panels at the slope of the stairs
   for j in range(6):
    u,v=j/6,(j+1)/6
    x=lerp(1.8,7.66,u)*s;x1=lerp(1.8,7.66,v)*s
    z,z1=lerp(-2.35,.25,u),lerp(-2.35,.25,v)
    quad('milky',(x,-.604,z),(x1,-.604,z1),(x1,-.604,z1+.94),(x,-.604,z+.94))
    beam('chrom',(x,-.604,z),(x,-.604,z+.95),.018)
    beam('silver',(x,-.604,z+.951),(x1,-.604,z1+.951),.035)
   for j in range(4):
    box('beech',s*5.92,-2.418+.493*j,-3.14+.15*j,3.37,.474,.196)
    box('oak',s*5.92,-2.418+.493*j,-3.32+.073*j,3.09,.408,.44+.15*j)
  # Continuous wall of square niches with sample book covers
  box('wood',0,1.768,-1.676,15.3,.16,3.83)
  for j in range(10):
   zz=-3.435+j*.39
   box('joinery',0,1.587,zz,15.43,.426,.03)
   if j==9:continue
   for i in range(34):
    x=-7.43+i*.45
    if abs(x)<.75:continue
    box(R.choice(['paper','paper','ivory','offwhite']),x,1.554,zz+.146,.192,.039,.265)
    if j%2==0:box('maple',x,1.534,zz+.157,.146,.01,.024)
  for u in points(-7.65,7.65,35):
   box('joinery',u,1.58,-1.62,.031,.465,3.761)
  box('joinery',0,1.58,.163,15.42,.482,.066)
  box('lamp',0,1.294,-1.09,1.37,.084,2.566)
  text3('墨池',0,1.24,-1.061,1.012,'piano','书',1.15,.066,vertical=True)
  box('seal',.594,1.178,-1.941,.163,.071,.445)
  for u in [-6.82,-4.99,-2.88,2.88,4.99,6.82]:
   area_light(u,.101,-.022,54,1.65,(1,.91,.826),(0,.32,-1),'墨池书墙')
  for v in [-6.36,-3.51,0,3.51,6.36]:
   area_light(v,-1.598,3.312,125,3.28,(1,.96,.93),label='书厅照明')
   area_light(v,3.314,3.312,103,3.21,(1,.927,.855),label='书厅照明')
  for s in (-1,1):
   box('beech',0,s*3.12,3.21,19.51,.32,.937)
   for z in [2.84,3.24,3.64]:box('striplight',0,s*2.951,z,19.31,.081,.034)
  box('paper',0,0,4.052,19.66,10.34,.25)
  for j in range(22):
   with at(-9.56+j*.907,0,0):
    for u in range(10):
     a,b=u/10,(u+1)/10
     za=3.91-.222*sin(a*pi);zb=3.91-.222*sin(b*pi)
     quad('offwhite',(a*.868,4.97,za),(a*.868,-4.97,za),(b*.868,-4.97,zb),(b*.868,4.97,zb))
    box('gold',.889,0,3.93,.039,9.94,.044)
  for x in [-5.99,0,5.99]:
   for y in [-.72]:
    cyl('silver',x,y,2.67,.009,1.19)
    for j in range(6):
     for i in range(8):
      with at(x,y,2.502+.087*j,i*45+22.5*(j%2)):
       r=.28+.22*sin(j*.6)
       beam('oyster',(r,.0,0),(r-.13,0,.14),r*.743,.022)
    sphere('lamp',x,y,2.604,.119,.119,.21,10,6)
  for x in [-8.877,-4.833,3.878,7.48]:pot(x,2.409,.185,.268,'hedge')
  for s in (-1,1):
   with at(s*5.85,-4.878,0,180):curtain(0,-.017,.185,4.47,2.68,5,3,'oak','glass3')
  with at(0,-4.84,.16,180):double_door(0,0,.02,3.38,2.73)
 for j in range(7):put('书架模块'+str(j%3),X+(j-3)*2.37,Y+4.629,.166)
 cam('56 墨池书墙与阶梯',(X+6.11,Y-3.73,1.77),(X-.6,Y+.54,-.41),22.3)
 cam('57 墨池书厅下层',(X-2.99,Y-4.26,-1.85),(X+.33,Y+.944,-.886),22.76)

def courts():
 group('08 田径场与球场')
 with mesh('室外体能区｜攀爬肋木、单杠和双杠'):
  base('fitness',33.42,92.91,.04,29.24,12.19,.103)
  for xx in [22.44,27.29,32.13,36.97,41.81,46.65]:
   for s in [-1,1]:
    x=xx+.92*s
    cyl('post',x,89.18,.142,.055,2.63,10)
    cyl('yellow',x,89.18,2.74,.061,.055,10)
    for y in [97.24,98.71]:cyl('post',x,y,.13,.044,1.32,n=9)
    rod('yellow',(x,97.14,1.495),(x,98.82,1.495),.047,n=10)
   rod('yellow',(xx-.93,89.18,2.72),(xx+.93,89.18,2.72),.041,n=10)
  for x in points(23.61,47.55,15):
   cyl('post',x,94,2.37,.049,.33,n=8)
   beam('post',(x,93.49,2.64),(x,94.52,2.64),.081)
   if x>23.65:
    for y in [93.51,94.5]:rod('yellow',(x-1.71,y,2.66),(x,y,2.66),.036,n=7)
  for x in [24.47,34.73,44.99]:
   box('wht',x,93.926,1.95,.654,.029,.318)
   box('sign',x,93.904,1.95,.627,.026,.293)
   text3('体能训练',x,93.883,1.953,.114,'paper','黑',1.17,.006)
  hedge(21.66,86.33,46.28,86.33,.78,1.26,'hedge')
  for j in range(34):leafpack((22.3+j*.71,86.51,.68),(.68,.66,.36),j%3,j+127,76,.148)
 cam('58 体能训练区',(43.66,92.026,1.566),(19.88,93.83,1.585),28)
 cam('59 乒乓与网球区',(3.7,95.64,9.49),(-21.63,102.9,.43),23.61)
 cam('60 运动场主席台',(13.26,6.3,1.706),(50.22,-.09,3.767),32)
 cam('61 足球场与跑道',(-38.71,-58.34,5.06),(5.53,18.37,1.994),24.52)
 cam('62 墨池书院',(-269.24,-61.89,1.71),(-286.74,-61.71,7.44),23.26)
 area_light(-276.69,-25.31,6.376,257,3.73,(1,.945,.851),(1,0,-.35),'书院门楣')
 cam('63 子云书院',(-278.36,-25.74,5.78),(-271.61,-25.77,5.52),16.68)
 cam('64 国际部内廊',(-308.03,148.86,1.95),(-296.83,147.71,1.93),26.6)
 cam('65 书院连桥',(-285.93,13.48,10.54),(-318.62,4.48,8.51),25.69)
 cam('66 天井露台',(-211.03,40.86,6.16),(-183.31,45.41,10.11),22.16)
 cam('67 中轴与广场',(-181.68,-102.68,45.45),(-182.82,-4.77,3.71),28.36)
 cam('68 格致楼全貌',(-128.48,141.14,48.93),(-202.91,54.62,14.3),30.37)
def landscape():
 group('12 国际交流中心')
 with mesh('交流中心｜庭院扇形校景陈设',-288.46,169,1.78,90):
  cyl('brass',0,0,0,.039,.356,10)
  # A fan displayed behind clear panels on the dark stone plinth.
  for i in range(18):
   a,b=map(radians,(19+142*i/18,19+142*(i+1)/18))
   def fan(t,r):return (r*cos(t),-.162-.057*cos((t-19*pi/180)*18/142*180),.119+r*sin(t))
   quad('violet' if i%2 else 'navy',fan(a,.25),fan(a,1.43),fan(b,1.43),fan(b,.25))
   beam('brass',fan(a,.072),fan(a,1.084),.015)
  for x in [-1.748,1.748]:
   cyl('silver',x,-.094,-1.411,.022,3.47,8)
  panel('milky',-1.748,1.748,.137,-1.419,2.1)
  area_light(2.2,-6.07,6.04,1820,5.3,(1,.945,.825),(-.4,1,-.73),'内院日光')
  box('silver',0,-.099,2.09,3.51,.042,.044)
 group('07 墨池图书馆')
 with mesh('水庭｜棋局和水生植物',-206,43):
  for i,(u,v) in enumerate([(2,1),(0,1),(-3,3),(-2,-1),(1,-1),(-3,-3),(4,-2),(2,0),(1,2),(1,1),(2,2),(-4,1),(-1,1)]):
   sphere('ivory' if i%2 else 'piano',-2.56+u*.068,.45+v*.061,1.408,.029,.029,.019,n=12,l=5)
  for j in range(9):
   x,y=R.choice([(.83,2.88),(-4.73,-3.23)])
   x+=R.uniform(-1.09,1.03);y+=R.uniform(-.66,.6)
   for i in range(20):
    a=i*2.396;t=R.uniform(.13,.419)
    p=x+t*cos(a),y+t*sin(a),.18+R.uniform(.43,.988)
    beam('leaf01',(x,y,.128),p,.012,.013)
    leafpack(p,(.1,.11,.07),i%3,j*100+i,6,.102)
def final_details():
 reading();courts();landscape();vestibule()

def vestibule():
 group('07 墨池图书馆')
 from interiors import entry
 material('blackmarble','20252B',.263,.178,'stone')
 x0,y0=-209.6,18.14
 with mesh('墨池｜弧形迎宾书架与木格栅服务台',x0,y0,.198):
  box('blackmarble',0,1.542,-.032,14.37,3.3,.066)
  box('paper',0,1.591,3.612,14.27,2.976,.143)
  box('beech',0,3.081,1.765,13.29,.052,3.544)
  for s in [-1,1]:
   box('grano2',s*2.877,.558,1.933,.28,1.61,4.03)
   box('grano2',s*6.865,1.507,1.802,.242,3.22,3.671)
  # Ten gently angled shelves, individual book spines and concealed shelf lighting.
  for k in range(13):
   a=(k-6)*.0674
   with at(7.82*sin(a)-.214,7.82*cos(a)-5.008,0,-degrees(a)):
    box('joinery',0,.083,1.73,.54,.071,3.39)
    box('oak',-.247,-.089,1.74,.026,.324,3.421)
    for j in range(9):
     z=j*.38+.192
     box('beech',0,-.066,z,.549,.384,.029)
     box('striplight',0,-.264,z-.004,.531,.017,.013)
     if (k*2+j)%3==0:continue
     if (k+j)%4==1:
      for b in range(5):
       box(R.choice(['teal','paper','oak','ivory','wood','ash','navy']),b*.072-.151,-.068,z+.139,.061,.198,R.uniform(.217,.282))
     else:
      col=R.choice(['paper','ash','navy','schoolblue','teal','ivory','ivory','paper'])
      box(col,.0,-.103,z+.153,.199,.076,.272)
      for i in range(3):box('maple',0,-.146,z+.212-i*.027,.146,.006,.005)
  for s in [-1,1]:
   with at(s*5.12,1.54,0,-s*90):
    box('oak',0,0,.32,.85,.751,.632)
    box('piano',0,-.041,.68,.941,.84,.081)
    box('ironLight',0,.054,.914,.115,.071,.436)
    box('frame',0,-.016,1.241,.638,.136,.421)
    box('glass',0,-.094,1.241,.538,.018,.332)
    pot(0,-.54,.025,.492,'hedge')
  with at(1.963,1.401):
   cyl('wood',0,0,.004,.717,.993,42)
   cyl('walnut',0,0,.031,.704,.136,42)
   for k in range(58):
    t=tau*k/58
    beam('oak',(.709*cos(t),.709*sin(t),.089),(.741*cos(t),.741*sin(t),.991),.059,.044)
   cyl('grano',0,0,.982,.791,.083,48)
   box('navy',0,.039,1.112,.648,.312,.058)
   box('paper',-.21,-.42,1.115,.234,.29,.081)
   box('maple',-.27,-.622,1.159,.297,.059,.204)
  for x in [-5,-2.41,.0,2.41,5]:
   box('striplight',x,1.5,3.521,2.14,.087,.037)
   area_light(x,1.38,3.335,131,2.17,(1,.927,.82),label='门厅书架顶灯')
  for u in [-4.27,4.27]:
   pot(u,1.56,.064,.493,'hedge')
 cam('71 图书馆弧形书架',(x0-1.57,y0+1.352,1.546),(x0+1.581,y0+2.491,1.372),20.456)
