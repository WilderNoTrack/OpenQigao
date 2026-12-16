"""Shared fitted-room library. Furniture is independent of permanent partitions.
One transformed instance per layer, never a copy per book, desk or handrail.
Local classroom faces +Y with windows on the left. Bedrooms face +Y to the window.
"""
from bays import *
from random import Random
import geometry as geo
from contextlib import contextmanager
from pathlib import Path
from palette import fill

fill("""
pearlwall F2EEE6 .82 0 stucco
ceratile DEDDD7 .39 .02
ceraline B6B6B1 .6 0
darkskirt 494C4C .3 .1 stone
studyfloor B9B6AE .31 0 stone
deskedge 29564C .42 .04
deskmint 5B9381 .36 .07
deskframe C6C8BD .36 .42
deskback 387568 .44 .04
clothbl D8EAF6 .79 0 fabric
slatebl 51677F .7 0 fabric
slatefold 3E5269 .74 0 fabric
lockera E8C9A0 .45 0 wood
lockerb D6B78E .5 0 wood
cloudwood E6C99B .46 0 wood
page FFFCF1 .73 0
bookmark DB624F .62 0
inkpine 173F35 .76 0
studybell 688083 .24 .4
boardtrim B1BBB9 .31 .4
graphite 262D2D .56 .2
bookblue 396192 .4 0
bookjade 478A75 .42 0
ledwhite F9FFFF .45 0 lamp
bedlinen 98C2DB .89 0 fabric
bedlinen2 6498BC .82 0 fabric
quilt 75A4C5 .82 0 fabric
roompane 88A6B5 .17 .24 clear
""")
# A registry, in the campus coordinate frame, is also used to validate door-level access.
ROOMS=[]
SCREENS=[]
LAND=.34
@contextmanager
def legacy_stream(span):
 # Retain the exact seeds of the existing gardens, paving, and adjacent buildings
 # when the furnishing mix changes. Counts refer to 32-bit draws in the base plan.
 snapshot=rng.getstate()
 try:yield
 finally:
  rng.setstate(snapshot)
  for _ in range(span):rng.getrandbits(32)
def register(kind,key,block,level,scale,door,walk,seat):
 a=degrees(atan2(geo.frame[1],geo.frame[0]))
 def world(x,y,z=0):return [round(v,5) for v in coord(x*scale[0],y*scale[1],z*scale[2])]
 ROOMS.append(dict(kind=kind,id=key,block=block,level=level,center=world(0,0),yaw=round(a,3),scale=scale,
                   door=world(*door),walk=[world(*p) for p in walk],seats=seat))
def save_index():
 (build/'rooms.json').write_text(json.dumps(ROOMS,ensure_ascii=False,indent=1),'utf8')
def thin_label(s,x,y,z,h,mat='ivory',font='黑',pitch=1.10,d=.005):
 # Remove sub-pixel font curves in near-view signs.
 for i,ch in enumerate(s):
  if ch==' ':continue
  glyph=letter(font,ch)
  if glyph is None:continue
  gl=sh.affinity.affine_transform(glyph.simplify(.007),[h,0,0,h,x+(i-(len(s)-1)/2)*pitch*h,z])
  profile(mat,gl,y-d,d)
def tally(num,x,y,z,h,mat='ivory'):
 # Small enamel plates with real strokes, one mesh per digit set.
 rows=['abcdef','bc','abdeg','abcdg','bcfg','acdfg','acdefg','abc','abcdefg','abcdfg']
 for j,n in enumerate(str(num)):
  u=x+(j-(len(str(num))-1)*.5)*h*.718
  for i,k in enumerate('abcdefg'):
   if k not in rows[int(n)]:continue
   m,p=[(0,.47),(.241,.232),(.241,-.232),(0,-.47),(-.241,-.232),(-.241,.232),(0,0)][i]
   box(mat,u+m*h,y,z+p*h,(.47 if not m else .078)*h,.007,(.079 if not m else .456)*h)
def books(x,y,z,n,r,dx=.17,dy=.25):
 for j in range(n):
  a,b=dx*r.uniform(.94,1.04),dy*r.uniform(.94,1.04)
  col=r.choice(['bookmark','bookblue','bookjade','gold','teal','paper','slatebl'])
  with at(x+r.uniform(-.02,.02),y+r.uniform(-.02,.02),z+j*.026,r.uniform(-8,8)):
   box(col,0,0,.012,a,b,.024)
   box('page',.004,0,.012,a-.004,b+.002,.018)
   if j==n-1:
    box('page',-.012,.041,.0246,.106,.042,.0011)
    box(col,-.016,.042,.0253,.079,.006,.0009)
def framed_door(w=1.15,h=2.49,sg=1,paint='oak',d=.206):
 # Origin at centre of a real wall opening, front faces -Y, hinges swing inward.
 for a in [-1,1]:
  base(paint,a*(w*.5+.041),d*.5,0,.082,d+.074,h+.041)
  base('cloudwood',a*(w*.5+.086),-.026,0,.018,.025,h+.074)
 box(paint,0,d*.5,h+.04,w+.16,d+.071,.082)
 box('darkskirt',0,d*.5,.003,w+.09,d+.127,.006)
 with at(sg*(w*.5-.022),d+.02,.018,90):
  # The glazed leaf is parked parallel to the interior partition.
  with at(w*.491,0,0):
   box(paint,0,0,.523,w*.978,.058,1.046)
   box(paint,0,0,h-.22,w*.978,.058,.368)
   for a in (-1,1):box(paint,a*(w*.489-.081),0,(1.04+h-.403)/2,.162,.058,h-1.445)
   window(0,.01,1.04,w*.978-.315,h-1.434,1,'walnut','roompane',0,False,.016,.027)
   for a in (-1,1):
    box('silver',w*.378,a*.046,.941,.062,.033,.19)
    box('graphite',w*.304,a*.084,.97,.185,.034,.031)
   box('ironLight',0,0,.112,w*.93,.06,.13)
def school_flag():
 with at(0,4.24,3.27):
  box('sign',0,.006,0,.868,.021,.586)
  for k,(x,z) in enumerate([(-.289,.145),(-.145,.231),(-.086,.174),(-.086,.089),(-.145,.033)]):
   r=.0865 if not k else .029
   ang=pi/2 if not k else atan2(.145-z,-.289-x)
   ring=[(x+cos(ang+i*pi/5)*r*(.382 if i%2 else 1),z+sin(ang+i*pi/5)*r*(.382 if i%2 else 1)) for i in range(10)]
   profile('yellow',ring,-.009,.005)
def school_envelope():
 # A permanent shell. Long walls run on Y. The court-side door wall occupies x=3.78..4.
 with mesh('教室结构｜墙裙与双门',asset=True):
  box('studyfloor',0,0,-.018,7.98,8.861,.036)
  box('pearlwall',0,0,3.778,7.91,8.86,.156)
  for s in [-1,1]:
   base('pearlwall',0,4.398*s,0,7.97,.064,3.79)
   base('cloudwood',0,4.345*s,0,7.561,.046,1.05)
   box('darkskirt',0,4.314*s,.061,7.54,.028,.122)
  with at(4.,0,0,90):
   for a,b in [(-4.43,-3.491),(-2.309,2.309),(3.491,4.43)]:
    wall('ceratile',a,0,0,b,.22,2.72)
    wall('darkskirt',a,-.02,0,b,.011,.129)
   for s in [-1,1]:
    with at(s*2.9,0,0):framed_door(1.17,2.48,s,'oak',.22)
    box('ceratile',s*2.9,.11,2.628,1.185,.22,.184)
   wall('pearlwall',-4.43,0,3.316,4.43,.22,4.08)
   window(0,.123,2.72,8.81,.596,8,'frame','roompane',0,False,.047,.058)
   for s in (-1,1):box('ivory',s*4.351,.1,3.021,.154,.227,.613)
   # Glazed drawings and image mounts, similar proportions to the school corridor.
   for x in [-1.32,.0,1.32]:
    box('oak',x,-.038,1.665,.795,.064,.583)
    box('paper',x,-.078,1.665,.749,.02,.552)
    box('grano',x,-.091,1.665,.601,.012,.398)
    for j in range(4):
     t=x+.112*j-.196
     box('walnut' if j==0 else 'stepDark',t,-.1,1.613+.045*j,.073,.008,.214-.025*j)
   box('slatebl',-3.858,-.088,2.23,.618,.142,.269)
   for s in [-1,1]:box('brass',-3.858+s*.289,-.162,2.23,.017,.018,.257)
   box('ledwhite',.18,-1.218,3.751,1.283,.221,.06)
   box('boardtrim',.18,-1.218,3.813,1.328,.268,.08)
  box('stepDark',-3.765,0,.435,.052,8.8,.87)
  box('grano2',-3.693,0,.874,.216,8.816,.049)
  box('darkskirt',-3.717,0,.064,.04,8.752,.128)
  for y in (-4.199,0,4.199):
   box('slatefold',-3.554,y,2.258,.152,.35,2.776)
  box('boardtrim',-3.561,0,3.599,.217,8.719,.082)
  # Maintains readable silhouettes in middle distance.
  box('boardtrim',0,4.241,1.884,5.828,.11,1.765)
  box('inkpine',0,4.166,1.877,5.704,.069,1.638)
  box('boardtrim',0,4.064,1.032,5.902,.225,.077)
  with at(-3.179,3.514,2.231,27):
   box('graphite',0,0,0,1.229,.127,.737)
   box('shade',0,-.078,0,1.156,.036,.672)
   box('silver',0,-.1,-.348,.052,.012,.014)
   beam('ironLight',(-.34,.07,0),(-.34,.07,1.49),.046)
  box('graphite',0,4.014,2.838,.167,.149,.162)
  rod('iron',(0,3.992,2.831),(0,3.844,2.831),.054,n=12)
  box('chalk',3.18,4.243,1.538,.331,.062,.299)
  for s in (-1,1):
   box('yellow',-2.965,4.242,1.866+s*.14,.137,.021,.25)
   for i in range(5):box('graphite',-2.965,4.228,1.787+s*.14+i*.042,.083,.005,.015)
  box('walnut',0,3.452,.072,6.03,1.539,.144)
  box('cloudwood',0,3.452,.152,6.082,1.555,.023)
  box('lockerb',0,-4.034,1.137,7.10,.577,2.264)
  box('ash',0,-4.033,2.293,7.15,.605,.06)
  box('oak',0,3.276,.648,1.264,.641,.992)
  box('cloudwood',0,3.276,1.156,1.399,.766,.077)

COLS=[-2.818,-2.125,-1.345,-.652,.652,1.345,2.125,2.818]
ROWS=[2.02-j*.856 for j in range(6)]
def study_seat(u,v):
 with at(u,v):
  box('deskedge',0,0,.751,.648,.459,.045)
  box('deskmint',0,0,.778,.633,.447,.016)
  box('deskframe',0,.012,.642,.55,.36,.172)
  box('shade',0,-.173,.641,.497,.015,.118)
  for s in [-1,1]:
   box('deskframe',.242*s,0,.337,.042,.057,.602)
   box('deskframe',s*.242,0,.039,.046,.428,.044)
   box('deskframe',s*.156,-.384,.239,.028,.032,.407)
   box('deskframe',s*.156,-.601,.413,.028,.036,.758)
   box('deskframe',s*.156,-.497,.029,.036,.336,.032)
  box('deskback',0,-.476,.44,.394,.356,.037)
  box('deskback',0,-.609,.735,.388,.052,.176)
def school_fittings():
 with mesh('室内陈设｜教室·六排课桌与柜扇',asset=True):
  for u in COLS:
   for v in ROWS:study_seat(u,v)
  for i,u in enumerate(centers(-3.533,3.533,14)):
   for j in range(4):
    box('lockera',u,-3.721,.335+j*.544,.495,.048,.536)
    box('graphite',u+.192,-3.691,.382+j*.544,.037,.022,.122)
    box('page',u-.09,-3.693,.514+j*.544,.145,.015,.044)
  for u in [-2.378,0,2.378]:
   for v in [-2.892,-.412,1.978]:
    for dy in [-.458,.458]:box('silver',u,v+dy,3.565,.014,.014,.28)
    box('boardtrim',u,v,3.403,.329,1.214,.063)
    box('ledwhite',u,v,3.364,.297,1.177,.023)
  for u in [-1.279,1.279]:
   for v in (-1.581,1.021):
    cyl('cc',u,v,3.226,.019,.502,7)
    cyl('lite',u,v,3.124,.133,.144,12)
    for a in [0,120,240]:
     with at(u,v,3.178,a):box('pale',.37,0,0,.579,.125,.019)
  # Ceiling cassette and chalk tray.
  box('lite',0,0,3.633,.91,.91,.118)
  box('cc2',0,0,3.565,.691,.691,.026)
  for k in range(12):box('lite',-.319+.058*k,0,3.543,.03,.666,.023)
  box('darkskirt',0,2.938,.743,.984,.048,.434)
  box('ash',0,2.908,.739,.926,.02,.381)
  box('graphite',.229,3.433,1.23,.499,.343,.059)
  box('seal',-.942,4.022,1.104,.173,.069,.057)
  for y in [-4.08,-2.1,.0,1.989,4.08]:
   N=7 if y in (-4.08,4.08) else 10
   for i in range(N):
    box('slatebl' if i%2 else 'slatefold',-3.5-(i%2)*.061,y+(i-(N-1)*.5)*.071,2.214,.081,.088,2.694)
 with mesh('室内近景｜教室·题字与钟表',asset=True):
  school_flag()
  thin_label('文明优雅',-1.309,4.344,3.261,.278,'sign','书',1.302,.026)
  thin_label('乐学善思',1.309,4.344,3.261,.278,'sign','书',1.302,.026)
  for a in (-1,1):
   box('ivory',a*2.996,4.226,3.278,1.119,.286,.388)
   for i in range(6):box('cc2',a*2.996,4.073,3.213+i*.027,.981,.012,.015)
  with at(3.121,4.268,2.529):
   # Wall clock beside the board, clear of the sliding panel and air conditioner.
   rod('graphite',(0,.015,0),(0,-.079,0),.212,n=32)
   rod('pale',(0,-.08,0),(0,-.088,0),.2,n=32)
   for i in range(12):
    a=i*pi/6
    beam('graphite',(.153*cos(a),-.095,.153*sin(a)),(.181*cos(a),-.095,.181*sin(a)),.014)
   for x,z in [(.112,.106),(-.084,.066)]:beam('graphite',(0,-.1,.0),(x,-.1,z),.021)
  # Sliding board with visible chalk line geometry.
  for x in [-2.744,2.744]:
   box('boardtrim',x,4.105,1.893,.032,.032,1.644)
   box('ironLight',x,4.052,1.755,.052,.066,.285)
  for j in [-2,-1,0,1,2]:
   box('wht',1.158+j*.134,4.053,1.087,.1,.022,.02)
  for yy in points(-3.464,3.464,9):box('ceraline',.04,yy,.0008,7.341,.008,.0016)
  for xx in points(-3.037,3.037,8):box('ceraline',xx,.1,.001,.008,7.91,.002)
  for s in (-1,1):
   with at(4.,0,0,90):
    for j in range(10):
     for a,b in [(-4.425,-3.502),(-2.297,2.297),(3.502,4.425)]:
      if s<0:box('ceraline',(a+b)*.5,-.002,.248+j*.232,b-a,.004,.007)
      for i in range(1,4):
       t=a+.572*i+(.284 if j%2 else 0)
       if t<b-.025 and s>0:box('ceraline',t,-.002,.363+j*.232,.006,.004,.222)
 for var in range(4):
  r=Random(66574+var)
  with mesh('室内点缀｜课堂·'+str(var+1),asset=True):
   for x in COLS:
    for y in ROWS:
     a=r.random()
     if a<.39:books(x-.068,y,.788,r.randint(1,4),r)
     elif a<.63:
      box('page',x,y,.79,.318,.221,.006)
      box('cc2',x,y,.794,.005,.216,.001)
      box('bookblue',x+.213,y,.794,.013,.157,.014)
     if r.random()<.099:
      cyl(r.choice(['schoolblue','pink2','pale','teal']),x+.23,y+.116,.788,.034,.196,8)
      cyl('silver',x+.23,y+.116,.984,.035,.025,8)
   for u in (-3.1,-1.85,2.684):
    with at(u,-3.989,2.328):
     cyl('terracotta',0,0,0,.113,.186,9,top=.147)
     for k in range(8):
      angle=r.uniform(0,6.28)
      rod('hedge' if k%2 else 'hedge2',(0,0,.17),(.196*cos(angle),.196*sin(angle),r.uniform(.23,.494)),.033,.012,n=5)
   books(-.447,3.236,1.195,4,r)
def classroom(label,block,lv,num,x,y,z,angle,length=8.86,depth=7.56,shot=False):
 if '教室结构｜墙裙与双门' not in meshes:
  school_envelope();school_fittings()
 sid=f'{label}·{lv+1}F·{num:02d}'
 scale=(depth/7.56,length/8.86,1.)
 with at(x,y,z,angle):
  for kind in ['教室结构｜墙裙与双门','室内陈设｜教室·六排课桌与柜扇','室内近景｜教室·题字与钟表','室内点缀｜课堂·'+str((block+lv*3+num)%4+1)]:
   put(kind,0,0,0,scale=scale,name=sid+'｜'+kind.split('｜')[-1])
  # Readable room code, not asserted to be the school's actual class allocation.
  with mesh(sid+'｜仿瓷门牌',4.166*scale[0],-3.858*scale[1],2.23,90):
   tally((lv+1)*100+num,0,-.002,0,.147)
  register('教室',sid,block,lv+1,scale,(3.99,-2.9),[(5.173,-2.9),(3.48,-2.9),(3.454,-3.096),(3.296,-3.126),(0,-3.126),(0,2.35)],48)
  if shot:
   cam('08 普通教室',coord(2.424*scale[0],-3.398*scale[1],1.654),coord(-.624,2.176,1.428),18.6)
   for u in [-1.84,1.84]:area_light(0,u,3.247,158,3.23,label='教室灯组')
   area_light(-3.02,.23,2.23,235,2.75,(.76,.89,1),(1,0,-.54),'窗边天光')
