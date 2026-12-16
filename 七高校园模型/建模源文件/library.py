"""明德楼与格致楼之间的墨池图书馆，实拍母题与示意内装。"""
from bays import *
from flora import leafpack
def shelves():
 for j in range(3):
  with mesh('书架模块'+str(j),asset=True):
   box('walnut',0,.154,1.27,2.36,.069,2.54)
   for x in (-1.164,0,1.164):box('wood',x,0,1.269,.054,.375,2.53)
   for z in points(.16,2.56,7):box('oak',0,0,z,2.39,.401,.043)
   for x in [-.574,.574]:
    for y in range(6):
     h0=.184+.4*y
     for i,u in enumerate(centers(-.524,.524,13)):
      if rng.random()<.12:continue
      cl=rng.choice(('ivory','paper','wood','maple','crimson','navy','schoolblue','oak','pale','court','paper','grano','grano3'))
      h=rng.uniform(.24,.356)
      base(cl,x+u,-.04,h0,.071,rng.uniform(.22,.31),h)
      if i%2==0:box('paper',x+u,-.205,h0+.063,.054,.009,.035)
   box('striplight',0,-.184,2.47,2.16,.049,.024)
 with mesh('四人阅览桌',asset=True):
  box('maple',0,0,.794,2.41,1.1,.066)
  box('ash',0,0,1,2.1,.067,.358)
  for s in [-1,1]:
   box('wood',1.07*s,0,.398,.088,.96,.759)
   for j in [-1,1]:
    with at(s*.644,j*.818,0,180 if j>0 else 0):
     box('wood',0,0,.486,.46,.445,.055)
     box('oak',0,-.195,.73,.461,.067,.39)
     box('dirt',0,0,.532,.43,.414,.043)
     for px in [-.176,.176]:
      for py in [-.18,.18]:box('wood',px,py,.239,.047,.047,.48)
     box('paper',0,.511,.842,.32,.31,.032)
def water_court():
 # Local XY. Width 13.6 m, depth 10 m.
 with mesh('墨池｜镜面水庭与汀步',-206,43):
  base('wet',0,0,.01,14.19,10.44,.083)
  slab('water',-6.84,-4.38,6.84,4.56,.134)
  for s in [-1,1]:
   box('granodk',s*6.73,0,.261,.42,10.38,.43)
   box('granodk',0,s*4.84,.261,13.32,.77,.43)
   for u in points(-5.8,5.8,8):cyl('lamp',u,s*4.79,.489,.055,.024,10)
  for i in range(34):
   box('walnut' if i%3 else 'rafter',4.34+.0662*i,-.087,.333,.0633,8.84,.311)
  for j,x in enumerate([-5.82,-4.96,-4.1,-3.24,-2.38,-1.52,-.66,.2,1.06,1.92,2.78,3.64]):
   y=.08 if j<6 else -.09
   box('step' if j<6 else 'grano2',x,y,.307,.608,1.046,.375)
  base('grano2',-2.64,.34,.089,2.75,2.92,.438)
  box('ivory',-2.64,.34,.55,2.88,3.06,.11)
  sphere('rock2',-2.52,.54,.938,.663,.673,.508,n=9,l=5,jitter=.16,sm=False)
  box('step',-2.56,.45,1.311,1.14,.897,.149)
  for i in range(13):
   for a in [-1,1]:
    box('rock3',-2.56+(i-6)*.068,.45,1.389,.007,.82,.005) if a<0 else box('rock3',-2.56,.45+(i-6)*.061,1.39,.924,.006,.005)
  for u in [-3.67,-1.56]:
   cyl('grano',u,.49,.598,.222,.526,12,top=.284)
  R=random.Random(813)
  for k in range(2):
   xx,yy=[(.61,2.28),(-4.48,-2.6)][k]
   for i in range(13):
    xp=xx+R.uniform(-1.33,1.21);yp=yy+R.uniform(-.9,.83)
    height=R.uniform(.24,1.37)
    sphere(R.choice(('rock','rock2','rock3')),xp,yp,.35,R.uniform(.36,.64),R.uniform(.28,.72),height,n=8,l=6,jitter=.23,sm=False)
   for i in range(9):
    p=(xx+R.uniform(-.88,.88),yy+R.uniform(-.47,.47),.52)
    q=(p[0]+R.uniform(-.48,.49),p[1]+R.uniform(-.45,.42),R.uniform(.88,2.65))
    rod('bark3',p,q,.068,.023,n=7)
    leafpack(q,(.73,.81,.39),i%3,k*151+i,182,.141)
  # concentric wakes break the surface at low fountains
  for x,y in [(1.09,-2.16),(-4.63,2.43),(3.49,2.85)]:
   for r in [.18,.27,.38,.53,.77]:
    marking('pools',x,y,r,.142,.026,n=34)
   sphere('skylight',x,y,.149,.21,.21,.15,n=10,l=6,jitter=.16)
  for i in range(16):
   with at(R.uniform(-4.9,3.7),R.choice([-1,1])*R.uniform(1.14,4.25),.149,R.uniform(0,360)):
    sphere('scarlet' if i%3 else 'paper',0,0,0,.167,.049,.028,n=6,l=3)
    tri('scarlet',(.12,0,.001),(.233,-.062,0),(.242,.058,.01))
 with mesh('水庭｜通高玻璃与露台栏板',-206,43):
  for a,w,d in [(0,13.83,5.04),(90,10.32,6.92),(180,13.83,5.04),(270,10.32,6.92)]:
   with at(0,0,0,a):
    curtain(0,-d,.322,w,3.863,round(w/1.38),2,'frame','clear',th=.071)
    box('iron',0,-d,3.498,w,.148,.169)
    box('grano2',0,-d,4.045,w,.27,.56)
    rail((-w/2,-d-.068,4.32),(w/2,-d-.068,4.32),1.095,1.58,nbar=4)
    if a%180==0:
     for u in [-4.97,-2.94,3.47,5.5]:
      box('red2',u,-d-.365,4.54,2,.55,.44)
      for v in range(9):
       sphere('pink3' if v%3 else 'hedge',u+(v-4)*.203,-d-.34,4.91,.263,.245,.22,6,4,jitter=.16)
  area_light(1,.2,10.8,2750,8.71,(.83,.94,1.),label='水庭天光')
 cam('12 墨池图书馆水庭',(-199.94,39.28,3.46),(-207.04,43.84,1.52),22.5)
 cam('13 露台俯看水庭',(-197.21,49.82,9.02),(-206.23,42.82,1.56),26)
def library():
 group('07 墨池图书馆')
 shelves();water_court()
 with mesh('图书馆｜露台与挑空'):
  layout=rect(-222.3,32.3,-166.0,54.58).difference(rect(-212.93,37.95,-199.07,48.05))
  poly('grano2',layout,4.31,.32,'ivory')
  poly('ivorypath',layout,.141,.15)
  for i in points(-220,-169,8):
   for v in [34.3,51.36]:
    base('wood',i,v,.13,.67,.67,3.88)
    box('oak',i,v,3.81,.846,.89,.306)
  for u in [-211,-202,-193,-184,-175,-169]:
   for v in [34.55,51.073]:
    box('striplight',u,v,3.834,3.83,.148,.096)
  for u in [-216,-208,-200,-192,-184,-176,-169]:
   for y in [35.12,50.84]:area_light(u,y,3.63,100,3.62,label='阅览区顶灯')
  for u in [-218,-195,-187,-179,-171]:
   area_light(u,42.93,3.62,130,4.22,label='书架顶灯')
   for y in (40.13,45.51):box('striplight',u,y,3.86,4.33,.143,.094)
  for a in [0,180]:
   with at(-194.02,43.39,.14,a):
    box('oak',0,-11.02,1.91,56.28,.182,3.87)
    for u in range(-25,26,5):
     window(u,-11.15,.68,3.51,2.41,4,'walnut','glass3',sill=True)
  for s in [-1,1]:
   with at(-194.08+s*27.96,43.44,.14,90*s):curtain(0,.02,0,22.14,3.91,17,2,'frame','glass2',doors=True)
  for u in range(8):
   box('oak',-205.54+u*1.156,36.61,.71,1.145,.72,1.12)
  box('ash',-201.53,36.59,1.294,9.62,.86,.105)
  box('oak',-201.53,35.98,.922,9.62,.639,.129)
  for u in centers(-206.28,-196.83,10):
   box('wood',u,35.46,.61,.47,.496,.082)
   box('wood',u,35.234,.842,.457,.062,.49)
   for s in [-1,1]:box('walnut',u+s*.187,35.475,.349,.057,.366,.46)
  for j in range(4):
   box('wood',-218.7+j*.89,40.1,.57,.82,.72,.72)
   box('maple',-218.7+j*.89,40.1,.954,.85,.766,.076)
 for j in range(8):
  put('书架模块'+str(j%3),-221.55,34.24+j*2.46,.16,90)
 for j in range(3):
  put('书架模块'+str(j%3),-218.5,35.2+j*7.46,.16,90)
 for j in range(10):
  for i in [0,1]:
   put('书架模块'+str((i+j)%3),-191.62+j*2.42,33.33+i*20.24,.16,180*(1-i))
 for j in range(8):
  for i in [0,1]:put('书架模块'+str((i+j)%3),-188.2+j*2.66,42.9+i*.35,.16,180*i)
 for y in [37.46,40.32,46.29,49.32]:
  for j in range(7):put('四人阅览桌',-191.13+j*3.74,y,.143)
 for y in [37.01,44.67,49.33]:
  put('四人阅览桌',-217.48,y,.143)
 cam('14 图书馆阅览区',(-195.58,42.11,1.88),(-181.14,38.22,1.35),27)
