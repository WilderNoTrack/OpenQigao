"""Editable, open-fronted glass and stone bays for campus entrances."""
from bays import *
material('dormline','A49B8C',.54)
material('hallfloor','C8C0B1',.23,.105)
material('badgeblue','145690',.38,.12)
material('porchfloor','B5B1A9',.25,.11,'stone')
material('lacquer','772535',.65)
material('lightbox','FFF3DB',.35,0,'lamp')
material('milkdoor','C8E0E3',.155,.17,'clear')
material('doorline','079FC4',.41,.15)
material('sash','293235',.31,.50)
material('porchseam','817F78',.55)
def gridwall(mat,x,y,z,w,h,n,m,d=.195,tint='porchseam'):
 box(mat,x,y+d/2,z+h/2,w,d,h)
 for u in points(x-w*.5,x+w*.5,n+1)[1:-1]:box(tint,u,y-.002,z+h*.5,.012,.006,h)
 for v in points(z,z+h,m+1)[1:-1]:box(tint,x,y-.003,v,w,.007,.012)
def glass_bay(x,y,z,w,h,n=4,bar='sash',glass='milky',horizontal=1,strip=None):
 with at(x,y,z):
  curtain(0,.002,0,w,h,n,horizontal,bar,glass,th=.058)
  if strip:
   for h0,k,dh in [(1.183,strip,.104),(1.113,'paper',.016)]:box(k,0,0,h0,w,.038,dh)
def glass_port(x,y,z,w,h,clear=2.48,dh=2.76,strip=None,open_angle=88,side=1,gl='milky',bar='sash',pull=True):
 """Open central leaves, glass sidelights and separate glazed transom. W is the full framed bay."""
 with at(x,y,z):
  a=(w-clear)/2
  assert a>=-.001 and dh<=h
  if h-dh>.015:glass_bay(0,.0,dh,w,h-dh,side*2+2,bar,gl)
  for s in [-1,1]:
   if a>.01:glass_bay(s*(clear+a)*.5,0,0,a,dh,side,bar,gl,strip=strip)
   base(bar,s*clear/2,0,0,.076,.141,dh)
   with at(s*(clear*.5-.047),-.049,0,-s*open_angle):
    wid=clear/2-.064
    c=-s*wid/2
    panel(gl,c-wid*.5,c+wid*.5,0,.033,dh-.036)
    for v in [0,-s*wid]:box('chrom',v,0,dh/2,.022,.037,dh-.04)
    for ht in (.06,dh-.063):box('silver',c,.0,ht,wid,.051,.068)
    if strip:
     box(strip,c,0,1.183,wid,.036,.104)
     box('paper',c,0,1.113,wid,.036,.017)
    if pull:
     for dy in (-.107,.107):
      rod('silver',(-s*(wid-.116),dy,.693),(-s*(wid-.116),dy,1.872),.023,n=8)
     for zz in [.817,1.732]:beam('silver',(-s*(wid-.116),-.115,zz),(-s*(wid-.116),.115,zz),.024)
  box(bar,0,0,dh,w,.112,.076)
  box('chrom',0,-.029,.012,w,.189,.022)
def badge(x,y,z,word='',w=.585):
 box('pale',x,y,z,w+.03,.035,.236)
 box('badgeblue',x,y-.024,z,w,.039,.207)
 if word:text3(word,x,y-.047,z,.108,'wht','黑',1.045,.007)
def lineslab(x,y,z,w,d,dx=1.15,dy=.79,mat='porchfloor',joint='cc2',th=.106):
 box(mat,x,y,z-th*.5,w,d,th)
 for u in points(x-w*.5,x+w*.5,max(2,round(w/dx)+1))[1:-1]:box(joint,u,y,z+.0009,.009,d,.0018)
 for v in points(y-d*.5,y+d*.5,max(2,round(d/dy)+1))[1:-1]:box(joint,x,v,z+.001,w,.009,.002)
def stone_steps(x,y,z,w,dep,rise,count,mat='step',gap=1.24):
 for i in range(count):
  a=y+dep*i/count;b=z+rise*(i+1)/count
  wall(mat,x-w/2,a,z-.026,x+w/2,a+dep/count,b)
  box('porchseam',x,a-.002,b-.024,w,.006,.011)
  box('stepLight',x,a+.031,b+.003,w,.041,.006)
  for u in points(x-w/2,x+w/2,1+round(w/gap))[1:-1]:
   box('grano3',u,a+dep/count*.5,b+.001,.008,dep/count,.002)
   box('grano3',u,a-.001,b-rise/(2*count),.008,.002,rise/count)
def open_pair(x,y,z,w,h,angle=91,mat='cc2'):
 for k in [-1,1]:
  with at(x+k*w*.5,y,z,-k*angle):
   box(mat,-k*w/4,0,h*.5,w*.5,.084,h-.045)
   box('silver',-k*(w*.5-.19),-.072,1.106,.052,.087,.359)
   box('silver',-k*(w*.5-.19),.072,1.106,.052,.087,.359)
   box('ironLight',-k*w/4,.0,.14,w*.5,.095,.186)
