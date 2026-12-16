from geometry import *
import palette as colors
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen

class Outline(BasePen):
 def __init__(self,gs):
  super().__init__(gs);self.loops=[];self.pts=[]
 def _moveTo(self,p):self.pts=[p]
 def _lineTo(self,p):self.pts.append(p)
 def _qCurveToOne(self,b,c):
  a=self.pts[-1];n=4
  for i in range(n):
   t=(i+1)/n
   self.pts.append(tuple((1-t)**2*x+2*t*(1-t)*y+t*t*z for x,y,z in zip(a,b,c)))
 def _curveToOne(self,b,c,d):
  a=self.pts[-1]
  for i in range(5):
   t=(i+1)/5
   self.pts.append(tuple((1-t)**3*x+3*t*(1-t)**2*y+3*t*t*(1-t)*z+t**3*w for x,y,z,w in zip(a,b,c,d)))
 def _closePath(self):
  if len(self.pts)>2:self.loops.append(self.pts)
  self.pts=[]
 def _endPath(self):self._closePath()
@lru_cache(None)
def font(key):
 path={'书':'STXINGKA.TTF','楷':'simkai.ttf','黑':'simhei.ttf','英':'times.ttf','行':'STKAITI.TTF','牌':'STXINWEI.TTF'}.get(key,key)
 for p in [Path(os.environ.get('CAMPUS_FONT','NoSuchFont')),Path('C:/Windows/Fonts')/path,Path('C:/Windows/Fonts/simkai.ttf')]:
  if p.is_file():
   f=TTFont(p,fontNumber=0);return f.getBestCmap(),f.getGlyphSet(),f['head'].unitsPerEm
 raise RuntimeError("请设置 CAMPUS_FONT 为支持中文的 TrueType 字体路径")
@lru_cache(None)
def letter(key,ch):
 cmap,gs,units=font(key)
 if ord(ch) not in cmap:
  if key!='楷':return letter('楷',ch)
  return None
 pen=Outline(gs);gs[cmap[ord(ch)]].draw(pen)
 shape=Polygon()
 for pts in pen.loops:
  pp=Polygon(np.asarray(pts)/units)
  if not pp.is_valid:pp=pp.buffer(0)
  shape=shape.symmetric_difference(pp)
 if shape.is_empty:return None
 shape=shape.simplify(.00215,preserve_topology=True)
 x,y,u,v=shape.bounds
 return sh.affinity.translate(shape,-(x+u)/2,-(y+v)/2)
def text3(s,x,y,z,size,mat='gold2',font='书',pitch=1.10,d=.045,vertical=False,rtl=False,stretch=1.):
 """Centred, extruded text. y is the back face, occupied span extends towards -Y."""
 if rtl:s=s[::-1]
 for i,ch in enumerate(s):
  if ch==' ':continue
  g=letter(font,ch)
  if g is None:continue
  u=(i-(len(s)-1)/2)*pitch*size
  gx=x+(u*stretch if not vertical else 0);gz=z-(u if vertical else 0)
  shape=sh.affinity.affine_transform(g,[size*stretch,0,0,size,gx,gz])
  profile(mat,shape,y-d,d)
def plaque(s,x,y,z,w,h,mat='mahogany',label='paper',rtl=False,fontsize=None):
 box(mat,x,y-.072,z,w,.16,h)
 for dx in [-1,1]:
  box('brass',x+dx*(w/2-.06),y-.163,z,.024,.028,h-.1)
  box('brass',x,y-.163,z+dx*(h/2-.06),w-.1,.028,.024)
 text3(s,x,y-.158,z,fontsize or min(h*.79,w/(len(s)*1.28)),label,pitch=1.17,d=.032,rtl=rtl)
def relief(mat,x,y,z,w,d,h,r=.04):
 # chest-high bevelled slabs/trim
 base(mat,x,y,z,w,d,h-r)
 a=w/2;b=d/2
 lower=[(x+a*i,y+b*j,z+h-r)for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 upper=[(x+(a-r)*i,y+(b-r)*j,z+h)for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 curadd(mat,lower+upper,boxfaces[1:])
def curadd(mat,v,f):
 import geometry as G
 G.cur.add(mat,v,f)
def window(x,y,z,w,h,n=3,bar='frame',glass=None,transom=.23,sill=True,deep=.05,th=.065,thin=False,shade=False):
 """Opening with mullions, transom and projecting sill, facing -Y."""
 glass=glass or rng.choice(['glass','glass','glass1','glass2','glass3'])
 panel(glass,x-w*.5,x+w*.5,y,z,z+h)
 w0=x-w/2;w1=x+w/2
 for v in points(w0,w1,n+1):
  box(bar,v,y-deep,z+h/2,th,deep*2+.012,h+.02)
 if transom:box(bar,x,y-deep,z+h*(1-transom),w,deep*2+.016,th)
 if not thin:
  for zz in (z,z+h):box(bar,x,y-deep,zz,w+th,deep*2+.02,th)
 if sill:box('cc2',x,y-.115,z-.033,w+.15,.32,.086)
 if shade:box('ironLight',x,y-.19,z+h*(1-transom)+.01,w+.12,.48,.055)
def curtain(x,y,z,w,h,n,nz,bar='frame',glass='reflect',doors=False,th=.075):
 with at(x,y,z):
  for i in range(n):
   a=-w/2+i*w/n
   for j in range(nz):
    mat=rng.choice(['reflect1','reflect','reflect','reflect2']) if glass=='reflect' else glass
    panel(mat,a,a+w/n,0,j*h/nz,(j+1)*h/nz)
  for u in points(-w/2,w/2,n+1):box(bar,u,-.044,h/2,th,.113,h+.03)
  for v in points(0,h,nz+1):box(bar,0,-.04,v,w,.105,th)
  if doors:double_door(0,-.16,0,min(3.6,w*.62),min(h-.04,3.2))
def double_door(x,y,z,w=3.1,h=2.8):
 window(x,y,z,w,h,2,'silver','darkglass',transom=.12,sill=False,deep=.066,th=.075)
 for i in (-1,1):
  box('silver',x+i*.15,y-.212,z+1.29,.04,.064,1.08)
  for k in [.84,1.74]:box('silver',x+i*.15,y-.14,z+k,.04,.14,.038)
 box('silver',x,y-.11,z+.105,w,.06,.16)
 box('schoolblue',x,y-.09,z+1.09,w,.014,.065)
def rail(a,b,h=1.08,spacing=1.55,mat='iron',posts=.048,nbar=2,pickets=False,cap=.07):
 # Ends are on the walking surface
 l=norm(sub(a,b));n=ceil(l/spacing)
 if l<.05:return
 def plus(p,t):return off(p,(0,0,t))
 for u in points(0,1,n+1):
  p=mix3(a,b,u);beam(mat,p,plus(p,h),posts)
 for v in points(.12,h-.11,nbar) if nbar else []:beam(mat,plus(a,v),plus(b,v),.032)
 beam(mat,plus(a,h),plus(b,h),cap,.06)
 if pickets:
  for u in centers(0,1,ceil(l/.145)):
   p=mix3(a,b,u);beam(mat,plus(p,.12),plus(p,h-.11),.02)
def stairs(x,y,z,w,length,rise,num,mat='step',nosing=True,parapet=False,parapet_h=.84):
 # bottom at y, climbs towards +Y
 run=length/num;dh=rise/num
 for i in range(num):
  a=y+i*run;b=z+(i+1)*dh
  wall(mat,x-w*.5,a,z-.025,x+w*.5,a+run+.001,b)
  if nosing:
   box('stepLight',x,a+.032,b-.019,w+.025,.106,.04)
   box('grano3',x,a+.119,b+.002,w-.02,.018,.005)
 if parapet:
  for i in (-1,1):
   with at(x+(w/2+.29)*i,y,z,90):
    y0=-.29
    profile('red',[(0,-.02),(length,-.02),(length,rise+parapet_h),(0,parapet_h)],y0,.58)
    beam('grano2',(0,0,parapet_h),(length,0,rise+parapet_h),.74,.17)
    beam('stepDark',(0,0,parapet_h-.13),(length,0,rise+parapet_h-.13),.67,.085)
    base('red',0,0,0,.6,.62,parapet_h+.03)
    box('step',0,0,parapet_h+.07,.74,.72,.14)
def pot(x,y,z,r=.54,flowers='pink3'):
 cyl('grano2',x,y,z,.54*r,.23*r,16,top=.56*r)
 cyl('grano2',x,y,z+.23*r,.4*r,.54*r,18,top=r)
 cyl('ivory',x,y,z+.76*r,1.04*r,.14*r,20)
 sphere('hedge',x,y,z+.94*r,.92*r,.92*r,.4*r,12,5,jitter=.09)
 for k in range(19):
  t=k*2.3999;rr=sqrt((k+.5)/19)
  sphere(flowers,x+cos(t)*rr*r*.8,y+sin(t)*rr*r*.8,z+(1.36-.3*rr*rr)*r,r*.22,r*.23,r*.15,n=5,l=3,jitter=.18)
def hip(x,y,w,d,eave,rise=2.2,mat='tile',edge='ivory',seams=True,hiplen=None):
 # Four sloped planes plus ridge tiles, valley and fascia trims.
 if d>w:
  with at(x,y,0,90):hip(0,0,d,w,eave,rise,mat,edge,seams,hiplen)
  return
 a=w/2;b=d/2;r=max(0,a-(b if hiplen==None else hiplen))
 c=[(x+i*a,y+j*b,eave) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
 l=(x-r,y,eave+rise);u=(x+r,y,eave+rise)
 if r>.0001:
  quad(mat,c[0],c[1],u,l);quad(mat,c[2],c[3],l,u);beam('ridge',l,u,.19,.16)
 else:
  tri(mat,c[0],c[1],l);tri(mat,c[2],c[3],l)
 tri(mat,c[1],c[2],u);tri(mat,c[3],c[0],l)
 for pt,top in zip(c,[l,u,u,l]):beam('ridgeLite' if mat=='roofsteel' else 'ridge',pt,top,.125,.09)
 if seams:
  for side in [-1,1]:
   for p in centers(-a+.1,a-.1,max(1,int(w/.425))):
    v=min(max(a-abs(p),0)/(a-r+.001),1)
    beam(mat if mat!='roofsteel' else 'ironLight',(x+p,y+side*b,eave+.006),(x+p,y+side*b*(1-v),eave+rise*v+.006),.035,.037)
   for p in centers(-b+.1,b-.1,max(1,int(d/.425))):
    v=(b-abs(p))/b
    beam(mat,(x+side*a,y+p,eave+.006),(x+side*(a-v*(a-r)),y+p,eave+rise*v+.006),.035,.037)
 box(edge,x,y,eave-.155,w+.11,d+.11,.31)
 box('coping',x,y,eave-.012,w+.13,d+.135,.061)
 box('cc2',x,y,eave-.324,w-.43,d-.43,.118)
def ac(x,y,z,w=.88):
 box('pale',x,y,z,w,.47,.56)
 cyl('silver',x+.28,y-.12,z-.35,.035,.72,n=5)
 with at(x,y-.25,z):
  rod('vent',(-.08,0,0),(-.08,-.025,0),.21,n=12)
  for a in (-.12,-.04,.04,.12):box('pale',-.08,-.03,a,.35,.02,.013)
def venttower(x,y,z):
 base('cc',x,y,z,1.18,1.25,1.76)
 for a in (0,90,180,270):
  with at(x,y,z,a):
   box('shade',0,-.633,1.29,.93,.06,.5)
   for v in [1.14,1.29,1.44]:box('ironLight',0,-.68,v,1,.1,.042)
 box('grano',x,y,z+1.81,1.4,1.46,.16)
def roofkit(x,y,z,n=3):
 for i in centers(x-1.2*n,x+1.2*n,n):
  box('cc',i,y,z+.15,1.86,2.08,.31)
  box('ironLight',i,y,z+.76,1.68,1.94,1.1)
  box('vent',i,y-.98,z+.76,1.43,.054,.84)
  cyl('shade',i,y,z+1.31,.64,.038,18)
  cyl('ironLight',i,y,z+1.36,.13,.074,9)
  for a in [0,60,120]:
   with at(i,y,z+1.39,a):box('cc2',0,0,0,1.38,.107,.04)
