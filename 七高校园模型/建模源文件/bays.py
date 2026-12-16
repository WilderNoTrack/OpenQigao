from details import *

def bay(x,y,z,w,h,style='office',mat='red',f=0,detail=1):
 """One masonry bay. Front lies on the local X axis."""
 with at(x,y,z):
  if style=='plain':
   base(mat,0,.2,0,w,.4,h);return
  if style=='clerestory':
   wall('vent',-w/2,0,0,w/2,.27,h)
   window(0,-.03,.29,w-.52,h-.54,4,glass=rng.choice(['glass3','glass2','glass1']),thin=True)
   box('ironLight',-w/2+.07,-.035,h*.5,.16,.22,h)
   return
  if style=='dorm':
   W=w*.62;z0=.94;height=h-1.37
   base(mat,0,.33,0,w,.28,h)
   base(mat,0,.11,0,w,.26,z0)
   base(mat,0,.11,z0+height,w,.26,h-height-z0)
   for a in [-1,1]:
    base(mat,a*(w+W)/4,.115,z0,(w-W)/2,.25,height)
   box('cc2',0,.023,.48,W,.13,.92)
   window(0,.154,z0,W,height,3,bar='ironLight',sill=True,thin=True,th=.055)
   if f%2==0:
    box('ivory',w/2-.022,.003,h*.5,.47,.19,h-.05)
    if f>0 and detail:box('vent',w/2-.03,-.088,h-.65,.39,.076,.42)
   else:
    box('vent',-w*.417,-.05,h*.52,.31,.057,1.52)
    box('pale',-w*.417,-.09,h*.49,.205,.072,1.12)
   return
  if style=='stone':
   base('grano',0,.38,0,w,.3,h)
   a=.7;ht=h-1.46
   for z1,z2 in ((0,a),(a+ht,h)):wall('grano',-w/2,0,z1,w/2,.4,z2)
   for s in [-1,1]:box('grano',s*(w/2-.34),.15,a+ht*.5,.68,.3,ht)
   window(0,.16,a,w-1.36,ht,max(2,int(w/1.6)),glass='glass2',thin=True)
   return
  if style=='ribbon':
   base(mat,0,.45,0,w,.23,h)
   base(mat,0,.15,0,w,.34,.93);base(mat,0,.15,h-.45,w,.34,.45)
   for u in [-1,1]:box(mat,u*(w/2-.25),.16,h/2,.5,.33,h)
   window(0,.19,.96,w-1,h-1.45,max(3,round(w/1.2)),bar='frame',shade=True,thin=True)
   return
  if style in ('academy','academy_edge'):
   z0=1.02;ww=w-1.18;ht=h-z0-.54
   if style=='academy':base(mat,0,.45,0,w,.27,h)
   # The end bay already has a solid masonry backing inside the 425 mm reveal.
   base(mat,0,.15,0,w,.3,z0);base(mat,0,.14,z0+ht,w,.32,h-z0-ht)
   for u in [-1,1]:box(mat,u*(w/2-.30),.15,z0+ht/2,.6,.3,ht)
   box('grano2',0,.128,z0+ht/2,.48,.34,ht)
   for s in [-1,1]:
    window(s*(ww+.48)/4,.165,z0,(ww-.48)/2,ht,3,th=.058,shade=detail>0,thin=True)
   box('deep',-w/2+.18,-.018,h/2,.068,.045,h-.68)
   return
  # Recessed double window with shared stone pier, pressed metal spandrels and lower louvres.
  z0=.81;ht=h-1.23
  p=.52;mid=w*.146;op=w-2*p
  base('shade',0,.43,0,w,.28,h)
  base('ironLight',0,.14,0,op,.13,z0*.64)
  base('vent',0,.15,z0*.64,op,.24,z0*.36)
  base('vent',0,.18,z0+ht,op,.13,h-z0-ht)
  for s in [-1,1]:
   box(mat,s*(w-p)*.5,.153,h/2,p,.33,h)
   box('deep',s*(w*.5-.067),-.017,h*.54,.13,.032,h-.88)
   if detail:box(mat,s*(w*.5-.163),-.058,h*.53,.068,.115,h-.73)
   wx=s*(op+mid)/4;ww=(op-mid)/2
   window(wx,.225,z0,ww,ht,2,glass=rng.choice(('glass','glass','glass1','glass2','glass3')),transom=.22,sill=True,shade=True)
   if detail:
    for o in [.55,.65,.75]:box('ironLight',wx,.025,o,ww-.07,.093,.036)
  base('grano2',0,.11,0,mid,.32,h)
  if detail:
   for t in points(.65,h-.52,5):box('cc2',0,-.053,t,mid,.014,.021)
  if f%2==0:box(mat,0,.12,h-.132,w,.27,.264)
def facade(x,y,z,w,deg,n,levels,h,style='office',mat='red',detail=True,skip=None):
 with at(x,y,z,deg):
  for j in range(levels):
   for i,u in enumerate(centers(-w/2,w/2,n)):
    if skip and skip(i,j):continue
    bay(u,0,j*h,w/n,h,style=style,mat=mat,f=i if style=='dorm' else j,detail=detail)
def bands(x,y,z,w,d,h,levels,mat='cc',dep=.24,hh=.11):
 for i in range(levels+1):box(mat,x,y,z+i*h,w+dep,d+dep,hh)
def balustrade(x,y,z,w,style='iron',mat='iron',detail=1):
 if style=='solid':
  box('ivory',x,y,z+.39,w,.2,.78)
  box('grano',x,y,z+.795,w+.05,.26,.06)
  rail((x-w/2,y,z+.8),(x+w/2,y,z+.8),.36,1.47,mat,.043,1)
 elif detail>0:
  rail((x-w/2,y,z),(x+w/2,y,z),1.12,1.65,mat,.055,3,pickets=detail==2)
 else:
  box(mat,x,y,z+.53,w,.09,.99)
def arcade(x,y,z,w,angle,n,h,levels,stone='ivory',solid=False,dep=2.45,slabs=True,pill=.48,detail=1,open_end=False,gaps=None):
 """Facade on the outside of an occupied gallery including a balustrade."""
 with at(x,y,z,angle):
  for u in points(-w/2,w/2,n+1):base(stone,u,.12,-.08,pill,.57,levels*h+.14)
  for j in range(levels):
   Z=j*h
   if slabs:box('cc',0,dep/2,Z-.1,w,dep,.2)
   box(stone,0,.105,Z+h-.288,w,.58,.58)
   if j==0:continue
   for u in centers(-w/2,w/2,n):
    if open_end and u>w/2-w/n:continue
    spans=[(u-w/n*.5+.18,u+w/n*.5-.18)]
    for lo,hi in gaps(j) if gaps else []:
     spans=[(a,b) for l,r in spans for a,b in [(l,min(r,lo)),(max(l,hi),r)] if b>a+.06]
    for a,b in spans:balustrade((a+b)*.5,.14,Z,b-a,'solid' if solid else 'iron',detail=detail)
   box('cc2',0,-.123,Z-(.049 if (open_end or gaps) else .02),w,.17,.08)
  if slabs:box(stone,0,dep/2,h*levels-.1,w,dep,.2)
def glassblocks(x,y,z,w,h,detail=1):
 panel('ice',x-w/2,x+w/2,y,z,z+h)
 if detail:
  for u in points(x-w/2,x+w/2,round(w/.23)+1):box('pale',u,y-.012,z+h/2,.014,.024,h)
  for v in points(z,z+h,round(h/.23)+1):box('pale',x,y-.012,v,w,.024,.014)
 for v in points(z,z+h,max(2,round(h/3.8)+1)):box('ironLight',x,y-.05,v,w,.08,.078)
def balconydoors(x,y,z,w,n,h,level):
 for j,u in enumerate(centers(x-w/2,x+w/2,n)):
  a=w/n
  box('grano2',u,y+.12,z+h/2,a,.22,h)
  if j%2==0:
   window(u+.48,y-.015,z+1.14,a-1.57,h-1.86,3,thin=True,glass='glass1',deep=.03)
   box('oak',u-a/2+.67,y-.04,z+1.26,1.03,.11,2.52)
   window(u-a/2+.67,y-.103,z+1.5,.61,.69,1,sill=False,transom=0,deep=.025)
   box('silver',u-a/2+.99,y-.17,z+1.03,.18,.05,.045)
   box('navy',u-a/2+.65,y-.108,z+2.83,.57,.07,.23)
  else:window(u,y-.02,z+1.14,a-.59,h-1.86,4,thin=True,glass='glass',deep=.035)
  if (level+j)%3==0:box('ivory',u,y-1.38,z+h-.28,1.2,.16,.1)
