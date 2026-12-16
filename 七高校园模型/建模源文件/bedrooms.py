"""Six-place dormitory fittings from the E25/E26 and V11 references.
The nominal 3.84 x 6.82 module is fitted to actual facade bays by a single transform.
"""
from roomkit import *
fill("""
bunkframe B5C2C6 .29 .53
bunkwhite EBF0EC .46 .21
bunkrail 818F91 .32 .45
pillcloth E6F0F2 .81 0 fabric
sheetblue A4D5EE .81 0 fabric
sheetgray D0DBE6 .79 0 fabric
sheetmint A8CFCB .83 0 fabric
quiltblue 548AB0 .74 0 fabric
quiltteal 458286 .84 0 fabric
quiltgray 7489A4 .82 0 fabric
deskpine E6C8A5 .42 0 wood
deskbirch EED8BD .57 0 wood
cupboard E2D9C5 .38 .02
ivorydoor DBE3D8 .48 .0
jadeentry 507C74 .26 .18
roomtile DBD9CE .21 .07 stone
dormceiling F8F4EC .712 0
""")
BAYS=(-.986,1.222)
def pad(mat,x,y,z,w,d,h,r=.093,n=2):
 # Rounded seams with inset upper loops. Eight-sided cushions avoid sharp mattress silhouettes.
 r=min(w*.46,d*.44,r)
 loops=[]
 for factor,height in [(.61,.0),(1.,.31),(.96,.712),(.41,.952)]:
  ring=[]
  for i,(u,v) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
   for t in np.linspace(pi*.5*i,pi*.5*(i+1),n+1):
    ring.append((x+(w/2-r)*u+cos(t)*r*factor,y+(d/2-r)*v+sin(t)*r*factor,z+height*h))
  loops.append(ring)
 for i in range(len(ring)):
  j=(i+1)%len(ring)
  for a,b in zip(loops,loops[1:]):
   geo.cur.add(mat,[a[i],a[j],b[j],b[i]],[(0,1,2,3)],True)
  geo.cur.add(mat,[ring[i],ring[j],(x,y,z+h)],[(0,1,2)],True)
  tri(mat,loops[0][j],loops[0][i],(x,y,z))
def bedroom_envelope():
 with mesh('寝室结构｜门洞、裙墙和柜体',asset=True):
  box('roomtile',0,0,-.015,3.84,6.831,.03)
  box('dormceiling',0,0,3.245,3.837,6.82,.152)
  for s in (-1,1):
   base('pearlwall',s*1.881,0,0,.078,6.82,3.262)
   box('darkskirt',s*1.834,0,.069,.024,6.723,.138)
   base('pearlwall',s*1.255,-3.307,0,1.332,.208,3.262)
   box('jadeentry',s*1.255,-3.415,.529,1.332,.019,1.058)
   box('darkskirt',s*1.255,-3.433,.077,1.332,.027,.154)
   box('jadeentry',s*1.255,-3.425,1.115,1.332,.03,.033)
   base('cupboard',s*1.309,-2.632,.011,.956,1.095,2.333)
   base('deskpine',s*1.302,-2.642,2.346,1.049,1.131,.044)
   for k in [-1,1]:
    box('deskbirch',s*.813,-2.619+k*.276,1.198,.057,.537,2.245)
    box('bunkrail',s*.765,-2.619+k*.081,1.164,.044,.032,.218)
   box('slatebl',s*1.18,3.261,1.956,.366,.142,2.172)
   box('ledwhite',0,s*1.301,3.092,.176,1.082,.056)
   box('silver',0,s*1.301,3.135,.209,1.123,.042)
  box('pearlwall',0,-3.307,2.921,1.221,.208,.679)
  with at(0,-3.413,0):framed_door(1.151,2.529,1,'jadeentry',.214)
  box('jadeentry',-.991,-3.451,2.051,.448,.075,.207)
  box('pale',1.406,-3.441,1.585,.262,.074,.373)
  for k in [-1,1]:box('ivorydoor',1.406+k*.06,-3.486,1.621,.084,.032,.131)
  box('paper',0,3.298,.493,3.789,.257,.986)
  box('grano2',0,3.151,.976,2.428,.406,.056)
  box('darkskirt',0,3.159,.064,3.716,.028,.128)
  box('ivorydoor',0,3.107,2.888,1.066,.369,.347)
  box('bunkrail',0,2.906,2.833,.965,.044,.102)
  box('pillcloth',0,2.891,2.781,.943,.061,.021)
  # Vent slots align under the fan coil, not across the sleeping berths.
  for s in (-1,1):box('dormceiling',s*1.621,3.318,2.094,.481,.193,2.193)
def bunk_frame(side,y):
 x=side*1.297
 with at(x,y):
  for xs in [-.487,.487]:
   for ys in [-1.037,1.037]:
    cyl('bunkframe',xs,ys,.006,.029,2.369,7)
    cyl('bunkrail',xs,ys,.003,.035,.064,7)
    cyl('bunkwhite',xs,ys,2.362,.03,.026,7)
   for u in [-1.011,.978]:
    beam('bunkwhite',(xs,u-.056,1.712),(xs,u+.068,1.712),.04)
   # Guard loop, with an opening on the ladder side.
   a=-.594 if xs*side<0 else -.934
   beamline('bunkframe',[(xs,a,1.71),(xs,a,2.012),(xs,a+.04,2.091),(xs,a+.102,2.133),(xs,.873,2.133),(xs,.955,2.072),(xs,.965,1.722)],.036,.032)
   beam('bunkframe',(xs,a,1.983),(xs,.974,1.983),.022)
   for yp in (-.174,.432):beam('bunkframe',(xs,yp,1.719),(xs,yp,2.114),.025)
   box('bunkframe',xs,0,1.682,.066,2.081,.111)
   box('bunkframe',xs,0,2.362,.034,2.081,.038)
  box('lockerb',0,0,1.693,.918,2.041,.061)
  for u in [-1.032,1.032]:
   box('bunkframe',0,u,1.68,.998,.056,.099)
   box('bunkwhite',0,u,2.326,1.011,.047,.096)
   box('bunkframe',0,u,2.014,1.013,.033,.039)
   box('bunkframe',0,u,1.859,1.013,.033,.039)
  for u in [-.991,-.644]:
   beam('bunkframe',(-side*.594,u,.044),(-side*.522,u,1.79),.042)
  for j in range(6):
   box('bunkrail',-side*(.581-.011*j),-.818,.247+j*.253,.072,.384,.035)
  if side>0:
   box('deskpine',0,0,.187,.942,2.037,.326)
   box('bunkframe',0,0,.364,.995,2.082,.053)
   for y in (-.505,.505):
    box('cupboard',-.484,y,.183,.033,.983,.289)
    box('ironLight',-.512,y,.267,.025,.138,.04)
  else:
   box('deskbirch',-.037,0,.756,.877,2.065,.071)
   box('deskpine',-.431,0,1.212,.05,2.023,.844)
   box('deskbirch',-.32,0,1.219,.268,2.022,.04)
   for u in [-.995,-.337,.337,.995]:box('deskpine',-.318,u,1.224,.299,.046,.857)
   for u in [-.997,.997]:
    box('deskpine',-.058,u,.389,.786,.056,.735)
   for u in [-.671,.0,.671]:
    box('deskpine',-.043,u,.641,.717,.654,.164)
    box('deskbirch',.317,u,.633,.041,.642,.149)
    box('bunkrail',.349,u,.655,.029,.159,.028)
    box('oak',.502,u,.447,.343,.353,.059)
    for k in (-1,1):
     box('bunkrail',.5,u+k*.137,.232,.283,.029,.399)
def bedroom_fittings():
 with mesh('室内陈设｜寝室·床架长桌六席',asset=True):
  for s in (-1,1):
   for y in BAYS:bunk_frame(s,y)
 with mesh('室内近景｜寝室·床帘和搁板',asset=True):
  for y in BAYS:
   for u in points(-.919,.919,14):
    for s in [-1,1]:box('oak',s*1.297,y+u,1.647,.907,.034,.043)
   for s in [-1,1]:
    for j in range(8):box('slatebl' if j%2 else 'slatefold',s*(1.101+j*.063),3.231-.044*(j%2),1.957,.073,.095,2.01)
   # Soft rolled net hem, draped between the corner posts.
   strip=[]
   for t in np.linspace(-1,1,18):
    x=.803+.014*sin(19*t)
    z=1.399+.193*t*t
    strip.append([(x,y+t,z),(x-.019,y+t,z+.122+.019*sin(21*t)),(x+.102,y+t,1.646)])
   for a,b in zip(strip,strip[1:]):
    for i in [0,1]:geo.cur.add('pillcloth',[a[i],a[i+1],b[i+1],b[i]],[(0,1,2,3)],True)
  for t in points(-3.18,3.118,10):box('ceraline',0,t,.001,3.755,.007,.002)
  for t in points(-1.398,1.398,5):box('ceraline',t,0,.0007,.006,6.317,.0014)
  for t in [-.191,.191]:
   box('pale',t,3.139,2.496,.048,.147,.168)
  box('bunkframe',0,3.104,2.571,2.42,.066,.051)
  for t in points(-1.16,1.16,16):box('bunkwhite',t,3.106,2.533,.023,.067,.104)

 for var in range(4):
  r=Random(91413+var)
  with mesh('室内陈设｜床品·'+str(var+1),asset=True):
   for x in [-1.297,1.297]:
    for y in BAYS:
     for z in ([1.731] if x<0 else [.394,1.731]):
      col=r.choice(['sheetblue','sheetblue','sheetmint','sheetgray'])
      duvet=r.choice(['quiltblue','quiltgray','quiltteal','bedlinen2'])
      pad(col,x,y,z,.908,1.986,.113,.075,1)
      pad('pillcloth',x,y+.768,z+.111,.757,.354,.124,.107,2)
      pad(duvet,x,y-.657,z+.117,.885,.539,.099,.091,1)
      pad(duvet,x,y-.652,z+.209,.875,.508,.087,.086,1)
      box('bunkwhite',x,y-.389,z+.189,.744,.012,.017)
  with mesh('室内点缀｜寝室·'+str(var+1),asset=True):
   for y in BAYS:
    for oy in [-.669,0,.669]:
     if r.random()>.42:
      box(r.choice(['bookmark','teal','ash','slatebl','blue']),-1.57,y+oy,1.374,.233,.448,.256)
      box('page',-1.447,y+oy,1.397,.009,.171,.046)
     else:
      for k in range(7):
       h=r.uniform(.236,.319)
       box(r.choice(['gold','navy','teal','seal','white','pink']),-1.591,y+oy-.181+k*.052,1.241+h*.5,.156,.047,h)
       box('page',-1.509,y+oy-.181+k*.052,1.194+h,.012,.034,.034)
     if r.random()<.477:books(-1.283,y+oy,.793,r.randint(1,3),r)
     if r.random()<.32:
      cyl('ivory',-1.126,y+oy+.211,.794,.057,.126,9)
      cyl('grano3',-1.126,y+oy+.211,.917,.047,.006,9)
      for i in range(3):
       a,b=r.uniform(-.03,.03),r.uniform(-.03,.03)
       rod('oak',(-1.126+a, y+oy+.211+b,.90),(-1.126+a*2,y+oy+.211+b*2,1.044),.007,n=5)
   for s in [-1,1]:
    with at(s*1.292,-2.563,2.371):
     box(r.choice(['schoolblue','slatebl','pale','ash']),0,0,.192,.722,.824,.37)
     box('bunkwhite',0,0,.374,.752,.856,.042)
     box('bunkrail',-s*.364,0,.286,.031,.188,.037)
def bedroom(label,block,lv,num,x,y,z,angle,width,length,shot=0):
 if '寝室结构｜门洞、裙墙和柜体' not in meshes:
  bedroom_envelope();bedroom_fittings()
 scale=(width/3.84,length/6.82,1.)
 sid=f'{label}·{lv+1}F·{num:02d}';var=str((2*lv+num+block)%4+1)
 with at(x,y,z,angle):
  for key in ['寝室结构｜门洞、裙墙和柜体','室内陈设｜寝室·床架长桌六席','室内近景｜寝室·床帘和搁板','室内陈设｜床品·'+var,'室内点缀｜寝室·'+var]:
   put(key,0,0,0,name=sid+'｜'+key.split('｜')[-1],scale=scale)
  register('寝室',sid,block,lv+1,scale,(0,-3.408),[(0,-4.116),(0,-3.411),(0,-2.03),(0,.466),(0,2.713)],6)
  if shot:
   tag={23:'23 六人寝室',109:'109 毓秀苑寝室',110:'110 含章楼寝室',111:'111 靠窗的长书桌',112:'112 毓秀苑窗边'}[shot]
   if shot in [111,112]:
    cam(tag,coord(.721,2.792*scale[1],1.532),coord(-.789,-1.284,1.287),18.6)
   else:
    cam(tag,coord(.016,-3.103*scale[1],1.541),coord(-.096,2.733*scale[1],1.361),18.18)
   if shot==23:
    for v in (-1.113,1.113):area_light(0,v,2.992,68,1.793,label='寝室顶灯')
