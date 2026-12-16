"""明德楼、格致楼、墨池图书馆与长跨天窗。尺寸基于航拍交会与正立面比例。"""
from bays import *
from flora import leafpack
X0=-182.6
FRONT=18.85
H=4.03
Z=4.32
EAVE=25.86
material('mingGlass','668EB5',.141,.432,'curtain')
material('mingGlass2','6F9CBE',.167,.46,'curtain')
material('mingStone','A49E93',.75,0,'cement')

def entrance():
 with mesh('明德楼｜石阶、平台与砖砌扶壁',X0,FRONT):
  base('red2',0,-1.62,0,18,4.25,Z-.18)
  box('step',0,-1.59,Z-.09,18.32,4.59,.18)
  stairs(0,-13.62,.06,17.55,9.84,4.26,28,'mingStone',nosing=False)
  for j in range(28):
   y=-13.62+j*9.84/28;z=.06+(j+1)*4.26/28
   box('grano3',0,y+.031,z-.04,17.54,.078,.019)
   box('step',0,y+.034,z-.014,17.54,.094,.027)
   for x in points(-7.92,7.91,11):
    box('grano3',x+(j%2)*.489,y+.175,z-.059,.011,.355,.124)
  for s in (-1,1):
   # The coping rises twice with a step-back halfway up the long flight.
   with at(9.062*s,-13.62,0,90):
    profile('red',[(0,.01),(9.88,.01),(9.88,5.094),(5.57,3.37),(4.81,3.11),(4.39,3.34),(0,1.16)],-.288,.576)
    for a,b in [((.0,1.18),(4.47,3.38)),((4.47,3.38),(4.89,3.11)),((4.89,3.11),(9.88,5.15))]:
     for mat,w,offset in [('stepDark',.728,0),('grano2',.77,.098)]:
      beam(mat,(a[0],0,a[1]+offset),(b[0],0,b[1]+offset),w,.113)
    box('grano',0,0,1.135,.266,.734,.208)
  for s in [-1,1]:
   u=s*9.05
   wall('red',u-.29,-3.88,Z-.28,u+.29,.01,Z+.86)
   box('grano2',u,-1.97,Z+.92,.74,3.97,.19)
   box('stepDark',u,-2,Z+.79,.72,3.92,.08)
   for i in range(9):
    t=(i+1)/10
    base('terracotta',8.46*s,-13.62+t*9.84,.06+ceil(t*28)*4.26/28,.52,.54,.36)
    sphere('hedge' if i%3 else 'hedge2',s*8.46,-13.62+t*9.84,.55+t*4.26,.336,.397,.233,n=9,l=5,jitter=.13)
    leafpack((s*8.46,-13.62+t*9.84,.563+t*4.26),(.397,.45,.288),i%3,9128+i+s*23,413,.069,not i%3)
   pot(11.06*s,-13.16,.065,.94)
   pot(7.21*s,-2.5,Z,.5)
  # removable plaza lettering
  box('ivory',0,-15,.23,6.27,.67,.31)
  text3('为党育人  为国育才',0,-15.08,.806,.69,'sign','黑',pitch=.94,d=.16,stretch=.97)
 with mesh('明德楼｜四层门厅、弧券与镀金楼名',X0,FRONT):
  for s in [-1,1]:
   glassblocks(10.76*s,.53,Z+.1,2.55,15.48)
   box('red2',11.98*s,.19,Z+8,.41,.72,16.08)
  # Three concentric red arch courses.
  def arch(rise,a=4.90,base=12.53):
   return [(x,base+rise*(1-(x/a)**2)*(.941+.059*(x/a)**2)) for x in points(-a,a,45)]
  low=arch(1.68)
  profile('red',[*low,(4.9,17.41),(-4.9,17.41)],-.45,.97)
  for i,(mat,w) in enumerate([('deep',.11),('red3',.2),('red2',.11)]):
   pts=arch(1.74+i*.24,4.99,12.57+.125*i)
   beamline(mat,[(x,-.49-i*.033,z) for x,z in pts],w,.16)
  for i in [-1,1]:
   wall('red',i*4.87,-.458,12.52,i*5.55,.424,17.414)
   for z,w,mat in [(12.04,.72,'ivory'),(12.23,.89,'grano'),(12.42,1.08,'ivory'),(12.64,1.12,'grano2')]:
    box(mat,5.05*i,-.51,z,w,.82,.205)
  # Curtain wall ends exactly under the arch.
  for j in range(10):
   a=-4.9+.98*j;b=a+.98
   h0=low[round(j*4.4)][1];h1=low[round((j+1)*4.4)][1]
   for k in range(5):
    bottom=Z+k*1.90
    cap1=min(bottom+1.91,h0) if k<4 else h0
    cap2=min(bottom+1.91,h1) if k<4 else h1
    quad(rng.choice(['mingGlass','mingGlass','mingGlass','mingGlass2']),(a,-.066,bottom),(b,-.066,bottom),(b,-.066,cap2),(a,-.066,cap1))
  for x in points(-4.90,4.90,11):
   h=12.53+1.68*(1-(x/4.9)**2)
   box('chrom',x,-.118,(Z+h)/2,.067,.132,h-Z)
  for z in [Z+.16,Z+2.83,Z+3.44,Z+5.46,Z+7.36,Z+8.03]:
   box('silver',0,-.115,z,9.84,.167,.087)
  double_door(0,-.24,Z,3.81,3.)
  for x in [-3.34,3.34]:window(x,-.23,Z+.04,2.69,2.84,2,'silver','glass1',sill=False)
  text3('明德楼',0,-.46,16.16,1.17,'gold2','书',1.16,.12,rtl=True)
  box('sign',-2.38,-.53,16.06,.158,.054,.17)
  box('grano',0,-.075,17.39,12.32,1.03,.48)
  window(0,.01,17.64,11.6,1.96,16,'frame','glass1',sill=False,deep=.084)
  box('grano2',0,.22,20.025,24,.77,.82)
  box('red',0,-.045,21.29,80.14,.66,1.85)
  box('ivory',0,-.687,20.268,24.86,2.889,.213)
  box('red',0,-2.023,21.314,25.58,.321,1.894)
  for side in [-1,1]:
   box('red',side*12.456,-1.046,12.61,.858,2.079,19.29)
   for k in range(4):
    box('deep',side*12.43,-2.087,6.27+3.92*k,.163,.027,3.268)
  for s in (-1,1):
   base('grano2',s*7.72,.08,17.73,3.74,.78,2.6)
   box('vent',s*7.54,-.332,19.02,.47,.034,1.93)
   box('grano',s*7.52,-.34,17.80,4.08,1.3,.52)
  # Actual apertures. The dark cavity has depth, not a decal.
 with mesh('明德楼｜双塔方孔花砖 120孔',X0,FRONT):
  for s in [-1,1]:
   mid=7.51*s
   base('red2',mid,.03,Z,3.8,1.02,13.33)
   box('shade',mid,-.51,Z+7.95,3.21,.1,8.85)
   a=rect(mid-1.88,Z,mid+1.88,17.62)
   holes=[]
   for center in (10.31,14.53):
    for x in points(mid-1.09,mid+1.09,5):
     for t in points(center-1.37,center+1.37,6):holes.append(rect(x-.153,t-.157,x+.153,t+.157))
   profile('red',a.difference(unary_union(holes)),-1.12,.62)
   box('red3',mid,-.89,17.48,3.95,.98,.16)
   box('step',mid,-.79,17.70,4.08,1.26,.32)
   wall('red',s*4.78,-.98,Z,s*5.68,.21,12.04)
   box('red2',s*5.34,-.76,14.84,.62,.72,5.72)
   wall('red',s*11.88,-.32,Z,s*12.34,.38,20.65)
   for j in range(4):box('deep',s*12.1,-.327,Z+2.19+j*H,.156,.047,3.24)
def mingde():
 group('01 明德楼')
 entrance()
 # main 81m block. Mask out the central portal from the structural wall.
 with mesh('明德楼｜结构与转角塔楼',X0,FRONT):
  for side in (-1,1):
   level=4.24 if side<0 else 0
   base('red2',25.94*side,6,level,27.12,10.14,21.42-level)
   box('red',side*36.44,.04,12.92,6.78,.77,18.73)
   base('red',side*38.29,1.54,Z,2.87,3,17.95)
   base('red',side*39.27,6.3,Z,.47,12.46,17.92)
   base('grano',side*37,1.17,0,5.61,2.33,Z)
   for u in [36,37.3]:
    window(side*u,-.04,.52,.87,2.92,1,'frame','glass1',sill=False)
  base('red2',0,8.33,0,32.4,5.32,21.6)
  box('cc',0,6,21.7,79.72,12.08,.84)
  box('cc2',0,6,22.17,80.34,12.88,.16)
  # ground floor is recessed under main arch
  for s in [-1,1]:
   box('grano2',s*24.6,.22,Z-.06,30.7,.76,.27)
   if s>0:box('grano3',s*24.6,.09,.23,30.7,.44,.43)
   else:
    wall('grano3',-39.95,-.13,.015,-30.11,.31,.445)
    wall('grano3',-23.94,-.13,.015,-9.25,.31,.445)
  base('grano',0,4.3,0,30,6.45,Z)
  # The ground-floor library frontage and side wings.
 with mesh('明德楼｜二至五层双联窗与百叶',X0,FRONT):
  for s in [-1,1]:
   facade(s*22.52,-.259,Z,20.42,0,3,4,H,'office')
   facade(s*22.46,-.025,.06,25.14,0,4,1,4.19,'stone',skip=lambda i,j:s==-1 and i<2)
   if s<0:
    bay(-32.654,-.025,.067,4.782,4.182,'stone')
    box('grano',-22.96,.27,2.14,1.61,.556,4.21)
   facade(s*39.92,7.1,Z,9.78,90*s,2,4,H,'ribbon')
   facade(s*39.9,6.28,.06,12.6,90*s,2,1,4.16,'stone')
  facade(0,13.59,Z,78.95,180,12,4,H,'office',detail=False)
  facade(0,13.59,.06,78.95,180,13,1,4.2,'stone')
  box('red',0,13.33,21.27,79.65,.64,1.82)
  for s in [-1,1]:
   box('red',39.7*s,6.86,21.29,.62,13.35,1.85)
   box('red',38.9*s,12.53,12.24,1.91,2.12,16)
 with mesh('明德楼｜顶层连续窗带与坡屋面',X0,FRONT):
  facade(0,.45,22.21,78.35,0,15,1,3.31,'clerestory')
  facade(0,12.93,22.21,78.35,180,15,1,3.31,'clerestory')
  for s in [-1,1]:facade(s*39.17,6.72,22.21,12.69,90*s,3,1,3.31,'clerestory')
  hip(0,6.95,81.78,15.72,EAVE,2.16,'tile')
  for x in (-5.04,0,5.04):
   base('grano',x,.58,EAVE+.07,3,3,1.66)
   box('grano2',x,.55,EAVE+1.74,3.16,3.13,.14)
   window(x,-.969,EAVE+.16,2.38,1.37,3,'ironLight','glass',transom=.0,sill=False)
 with mesh('墨池图书馆｜南立面门厅',X0-27.0,FRONT-.41):
  from interiors import entry
  box('grano',0,.09,3.71,6.2,.88,1.171)
  entry(-.38,.175,5.42,2.968)
  plaque('墨池图书馆',0,-.4,3.63,3.92,.91,rtl=True)
  for s in [-1,1]:
   box('grano',s*2.91,-.31,2.13,.45,.6,4.26)
   plaque_h(s*2.75,-.69)
  stairs(0,-2.15,.066,5.82,1.55,.12,2)
  pot(3.58,-1.65,.06,.62,'pink4');pot(-3.58,-1.65,.06,.62,'pink4')
 cam('02 明德楼正面',(-182.6,-70,2.10),(-182.6,17.3,10.95),32)
 cam('72 明德楼拱窗',(-182.61,-3.4,2.1),(-182.61,18.1,10.38),29.87)
 cam('03 拾级而上',(-166.1,-7,3.55),(-184,18.0,11.77),27)
def plaque_h(x,y):
 box('mahogany',x,y,1.86,.28,.12,2.69)
 text3('审是迁善' if x>0 else '模范群伦',x,y-.067,1.86,.226,'ivory','楷',pitch=1.76,vertical=True,d=.014)
def gezhi():
 group('02 格致楼与采光中庭')
 with mesh('格致楼｜北侧长翼及石材基座',-200.3,64.8):
  base('red2',0,0,.1,106.02,19.08,4.14)
  base('red2',0,0,8.34,106.02,19.08,13.77)
  # Recess behind the second storey of the south wall for the piano and museum.
  base('red2',28,0,4.22,48.8,19.08,4.14)
  base('red2',-39.97,0,4.22,18.18,19.08,4.14)
  for s in [-1,1]:
   box('red',s*49.13,0,12.88,8.7,20.64,18.70)
   box('grano',s*49.3,0,2.13,8.38,20.45,4.19)
   box('red',0,s*9.84,21.28,106.7,.78,1.82)
   facade(0,10.39*s,Z,89.55,90*(1+s),13,4,H,'office',detail=False,skip=lambda i,j:s==-1 and i==2 and j==0)
   facade(0,10.39*s,.04,90,90*(1+s),15,1,4.16,'stone')
   facade(53.57*s,0,Z,18.8,90*s,3,4,H,'office')
   facade(53.58*s,0,.06,19.2,90*s,3,1,4.18,'stone')
   facade(0,9.69*s,22.2,106,90*(1+s),20,1,3.32,'clerestory')
   facade(52.97*s,0,22.2,19.45,90*s,4,1,3.32,'clerestory')
  box('cc',0,0,22.13,107.3,20.75,.22)
  # east tower return
  base('red',55, -3.78,.04,5.49,13.53,22.27)
  facade(58.09,-3.7,2,11,90,1,4,4.54,'ribbon')
  facade(58,-3.7,22.25,13.1,90,2,1,3.28,'clerestory')
  with at(46.1,10.66,0,180):text3('格致楼',0,0,15.2,1.27,'ivory','书',vertical=True)
 with mesh('格致楼｜坡顶与屋脊设备槽',-200.3,64.8):
  hip(0,-.04,109.36,22.86,EAVE,2.56,hiplen=6.9)
  hip(51.5,-3.4,14.36,14.79,EAVE+.01,2.03)
  box('cc',-1,3.45,27.61,98.07,3.56,.5)
  for s in [-1,1]:box('ivory',-1,3.45+s*1.66,28.05,98,.23,.75)
  for x in points(-49.8,47.8,18):
   box('pale',x,3.45,28.02,.2,3.36,.76)
  for x in points(-45,42,9):ac(x,3.23,28.12)
 with mesh('明德与格致之间｜东端横翼',-158.2,42.82):
  base('red2',0,0,0,13.09,23.2,22.14)
  for s in [-1,1]:
   facade(6.96*s,0,.09,20.12,90*s,4,5,4.11,'ribbon')
   facade(6.64*s,0,22.14,20.41,90*s,4,1,3.31,'clerestory')
   box('red',6.67*s,0,21.35,.65,21.9,1.82)
  hip(0,0,15.0,32.55,EAVE+.025,2.04)
  with at(7.22,0,0,90):
   for x in points(-6.95,6.95,7):
    for iz in range(5):
     box('red',x,0,2.14+iz*4.1,1.16,.47,4.1)
 with mesh('中庭｜十六跨钢桁架玻璃采光顶',-191.75,43.37):
  area_light(0,0,20,5700,19,(.84,.91,1.),label='中庭散射日光')
  # glazed bridge canopy, hollow below
  size=52.8
  for i,x in enumerate(points(-26.4,26.4,17)):
   beam('ironLight',(x,-11,21.59),(x,11,21.59),.155,.23)
   for s in [-1,1]:beam('ironLight',(x,s*11.0,21.86),(x,0,23.63),.14,.15)
   for y in points(-10.5,10.5,13):
    beam('ironLight',(x,y,21.62),(x,y,23.6-.16*abs(y)),.051)
    if y<9.1:beam('chrom',(x,y,21.64),(x,y+1.75,23.59-.16*abs(y+1.75)),.038)
   if i>=16:continue
   for j in range(12):
    y=-11+j*22/12;t=y+22/12;z1=23.65-.16*abs(y);z2=23.65-.16*abs(t)
    quad('skylight',(x,y,z1),(x+3.3,y,z1),(x+3.3,t,z2),(x,t,z2))
    beam('chrom',(x,y,z1),(x+3.3,y,z1),.055)
    beam('ironLight',(x+1.65,y,z1),(x+1.65,t,z2),.05)
  for x in (-22.8,20.4):
   for h in (4.32,8.35,12.38):
    box('ivory',x,0,h-.17,3.12,22,.38)
    for u in [-1,1]:rail((x+1.45*u,-10.93,h),(x+1.45*u,10.93,h),1.13,1.32,pickets=True)
 with mesh('格致楼｜西端露台及栏杆',-235.9,44):
  base('red',0,0,0,28.2,21.18,4.1)
  box('grano2',0,0,4.22,28.7,21.5,.27)
  for s in [-1,1]:rail((s*14,-10.52,4.37),(s*14,10.52,4.37),1.14,nbar=4)
  for x in (-11,-7,-3,2):base('ivory',x,8,4.34,2.04,1,.51);sphere('hedge',x,8,5,1.18,.68,.55,jitter=.14)
 cam('04 玻璃天井',(-198.1,43.6,13.65),(-163.1,42.7,17.24),22)
