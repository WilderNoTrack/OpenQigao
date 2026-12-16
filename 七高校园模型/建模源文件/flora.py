"""Branched broadleafs, columnar trees, cycad fronds, tea hedges and planters.
The gallery uses companion low-poly crowns with the same skeleton and transforms.
"""
from geometry import *
import palette as colors
from random import Random
trees=[];shrubs=[]
def tree(x,y,h=10,r=3.8,kind='乔木',z=.02,support=False,hero=False):
 trees.append((x,y,z,h,r,kind,support,hero))
def bush(x,y,r=1,h=.96,kind='绿篱',z=.04):
 shrubs.append((x,y,z,r,h,kind))
def hedge(x1,y1,x2,y2,h=.8,w=.82,mat='hedge',z=.0):
 length=hypot(x2-x1,y2-y1)
 if length<.1:return
 with at((x1+x2)/2,(y1+y2)/2,z,degrees(atan2(y2-y1,x2-x1))):
  base(mat,0,0,.06,length,w,h-.13)
  for x in centers(-length*.5,length*.5,max(1,round(length/w))):
   sphere(mat,x,0,h-.145,w*.81,w*.54,.25,n=7,l=4,sm=True,jitter=.13)
def bedge(x,y,w,d,h=.5,mat='hedge'):
 base(mat,x,y,.13,w,d,h-.2)
 for a,b in [(x-w/2+.33,y-d/2+.33),(x+w/2-.33,y+d/2-.33)]:
  hedge(x-w/2+.33,b,x+w/2-.33,b,h,.65,mat)
  hedge(a,y-d/2+.33,a,y+d/2-.33,h,.66,mat)
def planter(x,y,w=2.85,h=.39,d=None,ring=False,stone=False,z=.064):
 d=d or w
 m='grano' if stone else 'red2'
 if ring:
  cyl(m,x,y,z,w/2,h,n=24)
  cyl('grano' if stone else 'walnut',x,y,z+h,w/2+.09,.105,n=24)
  cyl('dirt',x,y,z+h+.096,w/2-.24,.014,n=24)
 else:
  base(m,x,y,z-.075,w,d,h+.075)
  base('grano' if stone else 'walnut',x,y,h+z,w+.155,d+.155,.073)
  base('dirt',x,y,h+z+.073,w-.29,d-.29,.012)
  if not stone:
   for s in [-1,1]:
    box('wood',x,y+s*(d/2-.012),z+h+.08,w+.08,.14,.021)
    box('wood',x+s*(w/2-.012),y,z+h+.081,.14,d-.13,.024)
def cycad(x,y,z=0,size=1,seed=2):
 R=Random(seed)
 with at(x,y,z):
  cyl('bark',0,0,0,.22*size,.72*size,12,.31*size)
  for i in range(31):
   with at(0,0,.67*size,i*137.5):
    weight=R.uniform(.72,1.1)
    L=size*(.84+1.33*i/31)*weight
    H=size*(1.64-.88*i/31)*weight
    f=size*(.91-.99*i/31)
    ps=[(L*t,0,H*sin(pi*t)*.72+f*t) for t in points(0,1,10)]
    path3('leaf20',ps,size*.022,n=4)
    for j in range(1,21):
     t=j/21;u=L*t;v=H*sin(pi*t)*.72+f*t;w=size*(.25+.10*sin(t*pi))*(1-.63*t**4)
     for a in [-1,1]:
      tip=(u+size*.135,w*a,v-.17*w)
      tri(R.choice(['leaf21','leaf22','leaf22','leaf23']),(u-.046*size,0,v),(u+.04*size,0,v+.008),tip)
def leafpack(center,radius,typ,seed,count,size,isflower=False):
 # offset, azimuth and slope for individual diamond leaves
 gen=Random(seed);x,y,z=center;rx,ry,rz=radius
 colorset=['leaf%d%d'%(typ,i) for i in range(5)]
 for _ in range(count):
  a=gen.random()*tau;t=gen.uniform(-1,1);cosv=sqrt(1-t*t)
  reach=gen.uniform(.45,1.16);dx=cos(a)*cosv;dy=sin(a)*cosv
  X=x+dx*rx*reach;Y=y+dy*ry*reach;Z=z+t*rz*reach
  ang=a+gen.uniform(-2.1,2.1);sx,sy=cos(ang),sin(ang)
  length=size*gen.uniform(.68,1.33);ww=length*gen.uniform(.37,.72)
  lift=length*gen.uniform(-.9,.74);roll=ww*gen.uniform(-.8,.8)
  basecol=round(2+gen.uniform(-1.44,1.4)+t*1.04)
  k=colorset[max(0,min(4,basecol))]
  if isflower and gen.random()<.61:k=gen.choice(['pink3','pink4','pink','pink3','pink3','pink2'])
  quad(k,(X-sx*length,Y-sy*length,Z-lift),(X+sy*ww,Y-sx*ww,Z-roll),(X+sx*length,Y+sy*length,Z+lift),(X-sy*ww,Y+sx*ww,Z+roll))
def crown(kind,idx,low,hero=False):
 R=Random(15328+568*idx+sum(map(ord,kind)))
 col={'乔木':[0,1,2,1,7,0,3,5],'香樟':[2,0,5,1],'银杏':[3,1,7],'秋色':[4,6],'窄冠':[1,3,7,0],'花树':[2,0,6],'松柏':[5,0,2]}[kind]
 typ=col[idx%len(col)]
 label=kind+str(idx)+('·特写' if hero else '')+('·轻量' if low else '·叶片')
 if label in meshes:return label
 with mesh(label,asset=True):
  high=kind in ('窄冠','银杏','松柏')
  wood=R.choice(('bark','bark2','bark3'));first=R.uniform(2.62,3.56) if not high else 2.45
  rad=R.uniform(.168,.274)*(1.31 if high else 1)
  a=R.uniform(-.13,.13);b=R.uniform(-.11,.11)
  trunk=[(0,0,-.1),(a*.3,b*.3,1.13),(a,b,first),(a*1.22,b*1.6,5.4),(a*2,b,7.4),(0,0,9.4)]
  for j,(p,q) in enumerate(zip(trunk,trunk[1:])):
   rod('ivory' if j==0 else wood,p,q,rad*[1.18,1,.78,.54,.32][j],rad*[1,.78,.54,.32,.09][j],7 if low else 10,False,True)
  if not low:
   for j in range(5):
    ang=j*tau/5
    rod('bark',(0,0,.23),(.52*cos(ang),.52*sin(ang),.02),rad*.52,.032,n=6,cap=False, smooth=True)
  krot=R.random()*pi
  N=17 if high else 14
  for i in range(N):
   t=(i+.35)/N
   angle=krot+i*2.39996+R.uniform(-.32,.32)
   z1=first+t*(5.99 if high else 4.53)
   r=(2.55+.64*sin(pi*t))*(1-t**(1.54 if high else 2.82))*R.uniform(.77,1.21)
   if kind=='松柏':r*=1.25-.67*t
   z2=z1+R.uniform(.9,1.91)+(.62 if not high else -.32)
   b0=mix3((a,b,first),(a*1.5,b*1.5,8.3),(z1-first)/(8.3-first))
   b1=(a+r*.47*cos(angle+.16),b+r*.47*sin(angle+.16),lerp(z1,z2,.55))
   b2=(a+r*cos(angle),b+r*sin(angle),z2)
   r0=(1.02-t*.68)*rad*.5
   rod(wood,b0,b1,r0,r0*.67,5 if low else 7,False,True)
   rod(wood,b1,b2,r0*.67,.033,5 if low else 7,False,True)
   for j in range(6):
    u=j/5
    dr=R.uniform(.66,1.41);A=angle+(j%2-.5)*R.uniform(.5,2.2)
    start=mix3(b1,b2,.07+.93*u)
    end=off(start,(dr*cos(A)*.77,dr*sin(A)*.77,R.uniform(.19,1.33)))
    if not low:rod(wood,start,end,.048,.006,4,False)
    seed=R.randrange(1<<25);rs=R.uniform(.65,1.12)
    ry=rs*R.uniform(.78,1.24);rz=R.uniform(.55,1.08)
    if low:
     if j in (0,3,5):
      # lumpy silhouette with a low number of faces
      sphere('leaf%d%d'%(typ,1+(j+i*3)%3),*end,rs*1.39,ry*1.29,rz*1.32,n=5,l=3,sm=True,jitter=.21,rnd=Random(seed))
    else:
     leafpack(end,(rs,ry,rz),typ,seed,round(rs*rs*(245 if hero else 148)),.138 if hero else .18,kind=='花树' and j%3==1)
  return label
def shrubtype(kind,i,low):
 name='灌木·'+kind+str(i)+('·轻量' if low else '·叶片')
 if name in meshes:return name
 with mesh(name,asset=True):
  t={'绿篱':0,'深绿':2,'黄杨':3,'红檵木':6,'杜鹃':0,'桂花':1}[kind]
  R=Random(375+i*44)
  sphere('leaf%d%d'%(t,1 if not low else 2),0,0,.502,.945,.945,.50,n=12,l=7,jitter=.071,rnd=R)
  if not low:
   leafpack((0,0,.53),(1,1,.53),t,71235+i,1450,.081,kind=='杜鹃')
 return name
def plant():
 group('15 乔木与行道树')
 R=Random(2819)
 for i,(x,y,z,h,r,k,s,hero) in enumerate(trees):
  j=R.randrange(3 if hero else 6 if k=='乔木' else 3)
  rot=R.uniform(-180,180)
  scale=(r/3.93,r*R.uniform(.94,1.10)/3.93,h/10.26)
  for lo in [False,True]:
   name=crown(k,j,lo,hero and not lo)
   put(name,x,y,z,rot,scale,name=k+' %03d'%(i+1),lod='web' if lo else 'blender')
  if s:
   if '三角支撑' not in meshes:
    with mesh('三角支撑',asset=True):
     for a in [0,120,240]:
      with at(0,0,0,a):
       rod('walnut',(1.08,0,.03),(.149,0,2.34),.055,n=6)
       cyl('iron',0,0,2.1,.222,.155,n=10)
   put('三角支撑',x,y,z,rot)
 group('16 球灌木与花篱')
 for i,(x,y,z,r,h,k) in enumerate(shrubs):
  j=R.randrange(2);rot=R.uniform(-178,178)
  for lo in [False,True]:
   name=shrubtype(k,j,lo)
   put(name,x,y,z,rot,(r,r,h),name=k+' %03d'%(i+1),lod='web' if lo else 'blender')
 print('植栽',len(trees),len(shrubs))
