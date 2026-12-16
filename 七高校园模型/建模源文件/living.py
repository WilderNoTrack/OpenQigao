"""知辛堂、国际交流中心和两座宿舍楼。"""
from bays import *
from flora import tree,bush,hedge,planter
def housingwing(name,x,y,w,d,levels=6,rot=0,international=False,showroom=False):
 hh=3.73 if not international else 3.61
 height=levels*hh+.57
 with mesh(name+'｜砖墙、上下窗格与遮板',x,y,0,rot):
  W=w-1.89;D=d-1.84
  # leave a hollow ground floor for the accessible show room
  base('red2',0,0,hh+.39,W-1.02,D-1.15,height-hh-1.23)
  box('ivory',0,0,.134,W,D,.31)
  box('pale',0,0,hh+.28,W,D,.18)
  for s in [-1,1]:
   a=180 if s>0 else 0
   facade(0,s*D/2,.29,W,a,max(2,round(W/4.02)),1,hh,'stone','red2',False)
   facade(0,s*D/2,.29+hh,W,a,max(2,round(W/4.02)),levels-1,hh,'dorm','red2')
   box('cc',0,s*D/2,hh+.321,W+.09,.47,.237)
   base('red2',s*(W/2-.255),0,hh+.27,.447,D-.245,height-hh-.77)
   with at(s*W/2,0,0,90*s):
    for i in range(1,levels):
     for v in [-D*.32,D*.32]:
      window(v,-.068,i*hh+1.19,1.4,2.19,2,'ironLight','glass1',thin=True)
     box('cc2',0,-.04,i*hh+.255,1.95,.21,.29)
     window(0,-.044,i*hh+.76,.77,2.67,1,thin=True)
    facade(0,0,.23,D,0,4,1,hh,'stone')
    box('red',0,-.08,(height+hh)*.5,.16,.36,height-hh-.6)
  for xx in points(-W/2+2.3,W/2-2.3,round(W/16)+1):
   for s in [-1,1]:
    box('cc2',xx,s*(D/2+.14),.5*(height+hh),.083,.084,height-hh-.45)
    if int(abs(xx))%2==0:
     for j in range(1,levels):ac(xx-.84,s*(D/2+.3),j*hh+.84,.665)
 with mesh(name+'｜屋顶坡面及排气口',x,y,0,rot):
  hip(0,0,w,d,height,2.85 if d>17 else 2.21,'tile2')
  if showroom:
   for x0 in [-3.24,.7,3.24]:venttower(x0,.44,height+1.57)
  if showroom or international:
   box('cc2',0,-.4,height+2.49,10.4,4.24,.36)
   roofkit(.12,0,height+2.67,3)
def bed():
 with mesh('寝室｜单元床架',asset=True):
  for x in [-.482,.482]:
   for y in [-1.029,1.029]:cyl('silver',x,y,0,.031,2.01,n=7)
   rail((x,-1.02,1.65),(x,.53,1.65),.36,.81,'silver',.025,0,cap=.032)
  box('silver',0,0,1.61,1.01,2.112,.094)
  box('drape',0,0,1.735,.95,2.045,.149)
  box('drape2',0,.824,1.839,.897,.367,.135)
  box('schoolblue',0,-.706,1.895,.886,.59,.213)
  for x in [-.454,.46]:beam('silver',(x,-1.01,1.66),(x,-1.,2.45),.031)
  box('ivory',0,-1.006,2.52,.99,.071,.14)
def dormsample():
 bed()
 with mesh('六人寝室｜一间陈设示意',-156,111.65,.29):
  # four upper bunks, two lower bunks; desk run and overhead shelving on the other side
  box('ivorypath',0,0,.015,3.81,6.22,.062)
  box('ivory',0,0,3.35,3.81,6.22,.12)
  for s in [-1,1]:
   box('paper',1.84*s,0,1.71,.13,6.1,3.4)
   box('paper',0,3.11*s,1.71,3.8,.14,3.4)
   box('striplight',0,1.3*s,3.218,.25,1.23,.076)
   area_light(0,1.07*s,3.19,64,1.76,label='寝室顶灯')
  window(0,2.91,1.01,1.68,1.84,3,'frame','glass3',transom=.22)
  ac(0,2.754,3.026,1.12)
  for y in (-1.87,.36):
   for s in [-1,1]:
    for k in [-.23,.19]:cyl('silver',.74*s,y+k+.62,.03,.018,1.56,n=6)
    for k in range(5):
     box('silver',.74*s,y+.61,.28+k*.276,.054,.411,.029)
   base('ash',1.287,y,.05,1,2.12,.31)
   box('drape',1.31,y,.414,.93,2.035,.127)
   box('drape2',1.31,y+.844,.552,.86,.36,.165)
   box('maple',-1.29,y,.748,.88,2.09,.079)
   box('ash',-1.593,y,1.246,.258,2.04,.035)
   for u in [-.967,0,.969]:box('ash',-1.59,y+u,1.16,.31,.049,.742)
   box('oak',-.77,y,.482,.381,.434,.06)
   for j in (-.17,.17):box('ironLight',-.77,y+j,.25,.32,.035,.431)
   for j in range(5):box(rng.choice(['navy','crimson','teal','maple']),-1.552,y-.75+j*.052,1.366,.154,.041,.212)
  for s in [-1,1]:
   box('ash',s*1.31,2.14,1.023,.813,1.129,2.01)
   for v in [-1,1]:
    box('maple',s*.891,2.14+v*.273,1.06,.074,.53,1.91)
    box('silver',s*.836,2.14+v*.097,1.09,.046,.052,.195)
 for y in [-1.87,.36]:
  for s in [-1,1]:put('寝室｜单元床架',-156+s*1.28,111.65+y,.34)
 cam('23 寝室陈设示意',(-156,108.79,1.85),(-156,113.54,1.74),19)
def dorms():
 from residences import residences
 residences()
 dormsample()
 from shops import shops
 shops()
def international():
 group('12 国际交流中心')
 housingwing('交流中心南楼',-302.04,149.33,61.89,19.25,8,international=True)
 housingwing('交流中心北楼',-301.5,188.67,62.7,19.48,8,international=True)
 housingwing('交流中心西楼',-322.74,169.04,58.06,19.21,8,90,True)
 with mesh('国际部｜入口与雨棚',-302.2,140.48):
  stairs(0,-5.42,.087,12.06,3.41,1.28,9)
  box('grano2',0,-1.29,.686,12.81,2.78,1.33)
  curtain(0,-.474,1.354,12.3,3.44,10,2,doors=True)
  box('ironLight',0,-2.76,4.98,14.24,5.69,.583)
  box('frame',0,-5.61,5.48,14.27,.22,1.46)
  box('oak',0,-2.82,4.628,14.17,5.62,.069)
  for x in [-5,-2.5,0,2.5,5]:cyl('lamp',x,-3.62,4.55,.094,.12)
  text3('成都七中国际部',0,-5.74,5.741,.934,'ivory','黑',1.27,.118)
  text3('CHENGDU NO.7 HIGH SCHOOL INTERNATIONAL DEPARTMENT',0,-5.74,5.09,.241,'pale','英',.84,.049)
  for i in range(9):
   box(['violet','schoolblue','crimson'][i%3],0,-5.422+.379*i,.154+i*.142,3.17,.016,.135)
 with mesh('国际交流中心｜前庭与双层入口',-293.37,169,0,90):
  base('grano2',0,0,0,20.84,39.81,.154)
  base('cc2',0,-6.1,.127,13.5,19,.05)
  box('granodk',0,-4.91,.36,2.71,1.55,.378)
  box('wet',0,-4.91,1.16,1.43,1.39,1.23)
  base('red',0,7.29,.14,11.72,7.55,6.21)
  for s in [-1,1]:
   box('grano',s*7.31,5.13,2.45,5.72,2.74,4.61)
   glassblocks(s*7.82,3.61,.35,4.59,3.75)
   for u in [-12.41,-3.62,12.46]:
    xp,yp,_=coord(s*8.3,u)
    base('ivory',s*8.31,u,.13,2.32,5.33,.55)
    base('oak',s*7.61,u,.69,1.08,5.33,.138)
    hedge(s*8.6,u-2.3,s*8.6,u+2.3,.83,.97,'hedge2',.24)
    tree(-293.37-u,169+s*8.3,6.32,1.65,'银杏',.71)
  hip(0,7.31,14.17,9.46,7.03,2.41)
  curtain(0,3.28,.23,8.56,4.09,6,3,'frame','glass2',doors=True)
  for s in [-1,1]:box('red',s*4.69,3.31,2.45,.93,1.44,4.47)
  box('ivory',0,3.36,4.78,12.5,1.64,.52)
  curtain(0,3.32,5.06,9.2,1.45,8,1,'ironLight','glass')
 with mesh('交流中心｜玻璃砖内廊示意',-300,148.66,.38):
  box('ivorypath',0,0,0,26.23,2.76,.176)
  box('ivory',0,0,3.22,26.32,3.02,.18)
  for s in [-1,1]:
   box('grano2',0,s*1.476,1.57,26,.183,3.22)
   for i,u in enumerate(points(-10.5,10.5,6)):
    with at(u,s*1.33,0,0 if s>0 else 180):
     box('pale',0,-.021,1.27,1.111,.174,2.48)
     box('maple',0,-.128,1.28,1.021,.083,2.36)
     box('milky',-.18,-.171,1.73,.37,.043,1.19)
     box('chrom',.361,-.204,1.04,.209,.083,.042)
     for edge in (-1,1):box('silver',.55*edge,-.142,1.27,.045,.05,2.46)
     box('violet',.99,-.061,1.89,.429,.097,.832)
     box('paper',.988,-.12,1.764,.278,.022,.016)
     text3(str(101+i),.99,-.123,2.04,.142,'ivory','黑',.86,.012,vertical=True)
     if i in [0,4]:glassblocks(-1.23,-.061,.13,1.112,2.66)
  for i in range(8):
   x=i*3.14-11.08
   box('striplight',x,0,3.063,.72,.79,.119)
   area_light(x,0,2.96,78,1.88,label='国际部走廊')
  with at(12.41,0,0,-90):curtain(0,0,.04,3.23,3.3,4,2)
 cam('24 交流中心内院',(-272.42,169,2.63),(-299,169,6.48),28.5)


def canteen():
 from dining import easternface,diningatrium
 group('13 知辛堂')
 with mesh('知辛堂｜阶梯外廊、红砖窗间与玻璃砖顶层',-309.04,94.24):
  base('grano3',0,0,.04,57.84,51.86,1.14)
  for s in [-1,1]:
   for a,dist,w in [(0,25.81,57.64),(90,28.9,51.63)]:
    with at(0,0,0,a+(180 if s<0 else 0)),at(0,-dist):
     if a!=90 or s!=1:
      facade(0,0,1.17,w,0,7 if a==90 else 8,2,4.94,'academy','red')
      box('red',0,.2,10.88,w,.53,1.3)
     for u in centers(-w*.5,w*.5,12):
      box('vent',u,.28,13.31,w/12,.37,3.63)
      window(u-.611,.084,11.58,w/12-1.87,3.16,2,'ironLight','glass3',transom=.17,sill=False)
      glassblocks(u+w/24-.781,-.05,11.56,1.29,3.35)
      box('ironLight',u+w/24,-.095,13.24,.18,.33,3.66)
     box('cc',0,.103,15.15,w,.62,.5)
   if s>0:
    easternface()
    continue
   with at(s*28.92,0,0,90*s):
    for j in [-1,1]:
     box('red',14.81*j,-.34,5.72,3.51,1.36,9.28)
    # long recessed doors and the two stair flights
    curtain(0,-.415,1.231,27.18,3.94,16,3,'frame','glass',doors=True)
    box('red',0,-.544,5.39,30.26,1.31,1.02)
    for u in [-12.41,-5.04,5.04,12.41]:box('red',u,-.691,3.01,.98,1.06,4.62)
    for u in [-8.62,8.62]:double_door(u,-.733,1.23,4.21,3.41)
    base('step',0,-1.43,.02,30.35,2.91,1.195)
    stairs(0,-5.53,.05,30.35,2.71,1.17,8)
    box('red',0,-.32,10.837,11,.64,1.39)
    text3('知辛堂',0,-.659,10.85,1.07,'ivory','书',pitch=1.62,d=.1)
    text3('知辛堂',-14.87,-1.10,7.52,1.06,'gold2','书',1.38,.093,vertical=True)
  for z in (6.06,11.0):poly('ivorypath',rect(-28.71,-25.84,28.71,25.86).difference(rect(-6.41,-10.2,6.41,10.22)),z,.24)
  for u in points(-25.12,25.12,7):
   for v in points(-21.29,21.29,6):
    if abs(u)<6.74 and abs(v)<11:continue
    base('grano2',u,v,.045,.762,.762,15.43)
    box('cc3',u,v,1.41,.82,.82,.43)
 with mesh('知辛堂｜中央天窗、设备平台及坡顶',-309.04,94.24):
  for s in [-1,1]:
   hip(s*20.18,0,19.48,54.38,15.58,2.52,'tile2')
   hip(0,s*21.15,47.83,12.,15.561,1.62,'tile2')
  flat=rect(-13.2,-19.4,13.2,19.4).difference(rect(-5.98,-9.71,5.98,9.71))
  poly('pale',flat,15.77,.42)
  for u in [-10.13,10.13]:
   for v in points(-10.7,10.69,6):
    with at(u,v,15.82,90):roofkit(0,0,0,1)
  for j in range(7):
   y=-9.96+j*2.8457
   for s in [-1,1]:
    quad('skylight',(0,y,16.96),(s*6.3,y,15.8),(s*6.3,y+2.85,15.8),(0,y+2.85,16.96))
    beam('ironLight',(0,y,17),(s*6.3,y,15.88),.147)
  for v in [-17.,17.]:roofkit(0,v,15.78,4)
 with mesh('食堂联排餐桌',asset=True):
  box('ash',0,0,.745,3.17,.767,.084)
  for x in (-1.22,1.22):
   box('silver',x,0,.372,.071,.64,.70)
   box('ironLight',x,0,.072,.072,1.76,.065)
  for x in centers(-1.54,1.54,5):
   for s in [-1,1]:
    box('silver',x,s*.73,.278,.042,.057,.451)
    box('ironLight',x,s*.736,.124,.052,.36,.061)
    cyl('grano2',x,s*.72,.476,.186,.051,10)
    box('ivory',x,s*.908,.61,.31,.051,.263)
    sphere('grano2',x,s*.922,.745,.159,.029,.087,n=7,l=4)
 with mesh('知辛堂｜取餐口与采光井',-309.04,94.24,1.19):
  slab('pathblue',-28.17,-25.14,28.14,25.18,.02)
  for s in [-1,1]:
   with at(0,19.58*s,0,0 if s==1 else 180):
    box('wood',0,.57,.55,48.14,1.08,1.14)
    box('granodk',0,.57,1.121,48.45,1.52,.08)
    for i,u in enumerate(centers(-24,24,10)):
     box('frame',u,.06,3.02,4.81,.47,.95)
     box('darkglass',u,.38,1.87,4.7,.04,1.41)
     box('silver',u-2.37,.14,1.88,.074,.12,1.43)
     box('lamp',u,-.188,2.634,4.11,.055,.061)
     text3(str(i+1).zfill(2),u,-.21,3.09,.52,'ivory','黑',.66,.026)
     for k in range(6):box('silver',u-1.8+.71*k,.31,1.26,.53,.4,.17)
   for u in [-24.1,24.1,-16.85,16.85,-8.32,8.32]:
    for yy in [3,13]:
     box('striplight',u,s*yy,4.516,4.44,.25,.13)
     area_light(u,s*yy,4.37,310,4.22,label='知辛堂餐区')
   for i in range(27):box('oak',s*(8.26+i*.25),0,4.56,.11,34,.183)
   area_light(0,s*4,12.4,1302,7,label='食堂中庭')
 for j in range(2):
  for x in [-22.76,-18.92,-14.28,-10.64,10.76,14.29,18.85,22.58]:
   for y in [-15.23,-11.48,-8.17,-.03,8.17,11.48,15.23]:
    if j==0 and x>0 and abs(y)<.1:continue
    put('食堂联排餐桌',-309.04+x,94.24+y,1.21 if j==0 else 6.072)
 diningatrium()
 cam('25 知辛堂入口',(-257.791,81.453,2.289),(-279.664,92.418,6.479),18.976)
 cam('26 食堂一层',(-292.31,91.11,2.97),(-313.09,99.32,3.38),23)
