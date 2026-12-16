"""A continuous floorplate, corridors and two stairwells inside the existing dorm facades.
Door and shop geometry stays in residences.py and shops.py. Every flying furniture instance
is laid from a room index also used by the viewer and the bidirectional walker tests.
"""
from bedrooms import *
from dormpaths import *
from residences import REDFACE,WUFACE,SHOPW,EAV
NAME={4:'含章楼',5:'毓秀苑'}
ZEROTH={4:117,5:118}
def stairs_lobby(b):
 name=NAME[b]
 x0,y0,sign=SC[b]
 r=0 if sign>0 else 180
 with mesh(name+'｜楼梯间·双跑梯与中间平台',x0,y0,0,r):
  w=XHALF
  for s in (-1,1):
   base('dormceiling',s*(w+.058),DEPTH/2,TOP,.116,DEPTH,EAV-TOP-.385)
  for lv in range(5):
   lo=height(lv);hi=height(lv+1)
   h=(hi-lo)*.5;dy=S_RUN/NSTEP;dh=h/NSTEP
   wall('grano2',-w,S_RUN,lo+h-.188,w,DEPTH,lo+h-.056)
   wall('roomtile',-w,S_RUN,lo+h-.056,w,DEPTH,lo+h)
   base('dormceiling',0,DEPTH+.044,lo,2*w+.178,.088,hi-lo)
   box('jadeentry',0,DEPTH-.012,lo+h+.583,2*w,.026,1.142)
   for s in (-1,1):
    with at(s*HALF,0 if s<0 else S_RUN,lo+(0 if s<0 else h),0 if s<0 else 180):
     half=.779
     outline=[(0,-.145)]
     for i in range(NSTEP):outline+=[(dy*i,dh*(i+1)),(dy*(i+1),dh*(i+1))]
     outline+=[(S_RUN,h-.189)]
     with at(0,0,0,90):profile('stairgranite',outline,-half,half*2)
     for i in range(NSTEP):
      z=(i+1)*dh;d=i*dy
      box('darkskirt',0,d+.055,z+.002,1.536,.032,.004)
      box('stairy',-.689,d+dy/2,z+.003,.073,dy,.004)
      if i%3==0 or i==NSTEP-1:base('bunkrail',half-.043,d+dy*.5,z,.042,.042,1.003)
     for q in [.244,.493,.729,.967]:
      beam('stairwood' if q>.9 else 'bunkrail',(half-.043,0,q+dh*.5),(half-.043,S_RUN,h+q+dh*.5),.075 if q>.9 else .028)
     beam('jadeentry',(-half-.008,0,.545),(-half-.008,S_RUN,h+.545),.058,1.14)
    sy=y0+sign*(S_RUN+1.33)
   for a in [.244,.493,.729,.967]:
    beam('stairwood' if a>.9 else 'bunkrail',(-.078,S_RUN,lo+h+a+dh*.5),(.078,S_RUN,lo+h+a+dh*.5),.075 if a>.9 else .028)
   if lv:
    for a in [.244,.493,.729,.967]:
     beam('stairwood' if a>.9 else 'bunkrail',(-.078,0,lo+a+dh*.5),(.078,0,lo+a+dh*.5),.075 if a>.9 else .028)
   box('jadeentry',0,DEPTH-.086,lo+h+1.873,.647,.085,.541)
   thin_label(str(lv+1)+'F',0,DEPTH-.137,lo+h+1.884,.312,'paper','英')
   box('ledwhite',0,DEPTH-.117,lo+h+2.721,.911,.119,.124)
   area_light(0,DEPTH-1.289,lo+h+2.664,97,3.611,label='宿舍半层平台')
  z=height(5)
  rail((-w,-.04,z),(-.013,-.04,z),1.093,.93,'bunkrail',.052,3,True)
  for l in range(6):
   z=height(l)
   box('pearlwall',0,.025,z+2.779,2*w+.181,.181,.623)
   box('jadeentry',0,-.087,z+2.743,1.017,.073,.395)
   thin_label('楼梯 '+str(l+1)+'F',0,-.141,z+2.738,.156,'white','黑')
 cam(('115 含章楼折返梯' if b==4 else '116 毓秀苑折返梯'),(x0-sign*.863,y0-sign*.894,height(2)+1.603),(x0+sign*.12,y0+sign*4.875,height(2)+2.289),18.988)
def footprint(b,lv):
 if b==4:
  shape=unary_union([rect(-180.769,102.421,-125.303,120.212),rect(-194.007,GY+.082,-125.303,159.511),rect(-137.956,120.18,-125.303,GY+.119)])
  if lv==0:
   shape=shape.difference(rect(-134.749,WUFACE-SHOPW/2-.088,-124.98,WUFACE+SHOPW/2+.082))
 else:
  shape=unary_union([rect(-250.41,120.217,-210.641,137.992),rect(-250.41,159.627,-195.157,177.419),rect(-250.41,137.96,-237.724,159.69),rect(-210.372,GY+.07,-194.088,159.79)])
  if lv==0:
   shape=shape.difference(rect(-251,REDFACE-SHOPW/2-.09,-240.957,REDFACE+SHOPW/2+.09))
   shape=shape.difference(rect(-210.564,GY-.408,-193.97,GY+17.718))
 if lv>0:
  x,y,s=SC[b]
  shape=shape.difference(rect(x-XHALF,min(y,y+DEPTH*s),x+XHALF,max(y,y+DEPTH*s)))
 return shape
def centerline(a,b,mat,end=None):
 w=b-a
 for t in centers(a,b,max(1,round(w/5.06))):
  box('ledwhite',t,0,3.009,1.091,.203,.041)
  box('silver',t,0,3.057,1.166,.244,.056)
 for t in centers(a,b,max(1,round(w/9.63))):
  area_light(t,0,2.941,57,2.973,label='宿舍内廊灯')
 for s in (-1,1):
  box(mat,(a+b)*.5,s*1.027,.001,w,.055,.002)
  box('ceraline',(a+b)*.5,s*.934,.001,w,.013,.002)
for i in [0,1]:material('drmetal'+str(i),['C0C7BE','829D95'][i],.41,.29)
def plate(i,x,y,z,angle=0):
 with at(x,y,z,angle):
  tally(i,0,-.004,0,.129,'white')
def interior(b,lv):
 name,ys,yn,xpass,a,c,d=WINGS[b]
 z=height(lv)
 with mesh(name+'｜'+str(lv+1)+'F·内廊与分层楼板',0,0,z):
  shape=footprint(b,lv)
  poly('roomtile',shape,-.005,.193,'pale')
  if lv==5:poly('dormceiling',shape,3.438,.188)
  for segment,edge in [(ys,a),(yn,c)]:
   l,r=sorted((d,edge))
   with at(0,segment):
    centerline(l,r,'jadeentry')
    box('ivory',(l+r)*.5,0,3.21,r-l,2.655,.212)
    for u in points(l,r,round((r-l)/1.061)):box('ceraline',u,0,-.002,.012,2.422,.006)
    for u in points(l,r,round((r-l)/1.222)):box('ceraline',u,0,3.102,.019,2.422,.017)
    for end in [l+.811,r-.844]:
     box('teal',end,0,2.779,.071,.728,.242)
     for s in (-1,1):
      with at(end+.064*s,0,2.78,90*s):
       thin_label(str(lv+1)+'F',0,0,0,.156,'white','英')
  with at(xpass,0,0,90):
   centerline(ys+1.375,yn-1.371,'jadeentry')
   box('pearlwall',(yn+ys)/2,0,3.211,yn-ys-2.72,2.572,.218)
  if b==5:
   # Inboard end of the residential block is separated from the other U at its party wall.
   if lv>0:
    wall('ivorydoor',-210.074,GY+.689,.0,-209.932,159.616,3.474)
    wall('pearlwall',-194.541,GY+.32,0,-194.232,159.982,3.46)
    wall('roomtile',-210.07,GY+.494,-.017,-194.106,159.911,.006)
    for t in [145.221,151.34,156.441]:
     for x in (-206.368,-198.386):
      box('ledwhite',x,t,3.173,1.286,.271,.068)
     area_light(-202.321,t,3.02,124,5.244,label='宿舍自习角')
    for x in [-206.973,-201.735,-196.934]:
     with at(x,154.88 if lv==1 else 151.924):
      box('cloudwood',0,0,.764,2.86,1.236,.077)
      for s in (-1,1):
       box('drmetal0',s*1.157,0,.379,.109,1.066,.707)
       for u in [-.877,0,.877]:
        box('teal',u,s*.916,.449,.438,.442,.073)
        box('drmetal0',u,s*.916,.219,.306,.318,.409)
   for t in [160.498,164.162,167.512]:
    box('ledwhite',-207.796,t,3.015,.191,1.14,.047)
   if lv==0:
    box('roomtile',-207.85,159.837,-.015,2.758,2.055,.029)
   wall('ivorydoor',-204.194,159.892,0,-204.006,167.156,3.472)
   wall('ivorydoor',-200.525,159.892,0,-200.388,167.156,3.472)
  if b==4 and not lv:
   for t in [114.919,118.061]:
    box('ledwhite',-167.642,t,3.176,.203,1.107,.057)
   for s in (-1,1):
    box('ivorydoor',-167.536+s*2.159,116.435,1.756,.181,7.647,3.518)
    box('jadeentry',-167.536+s*2.051,116.412,.568,.054,7.581,1.136)
   wall('roomtile',-169.566,119.512,-.011,-165.343,120.803,.003)
   area_light(-167.621,116.391,3.075,87,4.118,label='含章楼过厅')

  # Wayfinding bands and a bench where the long corridors turn into the shorter return.
  xx=-125.926 if b==4 else -249.804
  for t in [ys,yn]:
   box('jadeentry',xx,t,.424,.391,1.854,.082)
   for k in (-.651,.651):box('drmetal1',xx,t+k,.201,.317,.154,.398)
def add_row(b,lv,wing,low,high,n,y,ang,skip=(),shots=None,start=0):
 w=(high-low)/n
 length=7.442
 if wing in ['西翼','东翼']:length=7.663
 gallery=NAME[b]+wing
 ts=centers(low,high,n)
 nums=[]
 for i,q in enumerate(ts):
  if i in skip:continue
  rt=ang==90 or ang==-90
  x0,y0=(y+sin(radians(ang))*(length/2+.256),q) if rt else (q,y-cos(radians(ang))*(length/2+.256))
  width=w
  if not rt and i==0:width-=.48;x0+=.24
  if not rt and i==n-1:width-=.48;x0-=.24
  if b==4 and wing=='北翼' and start==44 and i==4:
   # First occupied bay beside the common wall of the two residential wings.
   margin=-193.655-(x0-width*.5)
   width-=margin;x0+=margin*.5
  shot=shots.get((lv,i),0) if shots else 0
  z=height(lv)
  num=start+i+1
  bedroom(gallery,b,lv,num,x0,y0,z,ang,width,length,shot)
  with at(x0,y0,z,ang):
   nums.append((num,*coord(-.991*width/3.84,-3.496*length/6.82,2.051)))
 with mesh(gallery+'｜'+str(lv+1)+'F·廊道门号'):
  for num,x,y,z in nums:plate((lv+1)*100+num,x,y,z,ang)
def furnished_dorms():
 for b in [4,5]:
  name,ys,yn,x,a,c,d=WINGS[b]
  group('11 生活区·学生宿舍')
  stairs_lobby(b)
  for lv in range(6):
   interior(b,lv)
   if b==4:
    add_row(4,lv,'南翼',-180.82,XEAST,14,102.329,180,shots={(0,6):23,(1,6):110,(3,8):111})
    add_row(4,lv,'南翼',-180.82,-138.09,12,120.322,0,skip=(2,3,4) if lv==0 else (2,),start=14)
    add_row(4,lv,'北翼',-194.027,XEAST,18,159.613,0,start=26)
    add_row(4,lv,'北翼',-210.516,-138.09,18,GY,180,skip=range(4) if lv else range(10),start=44)
    if lv:add_row(4,lv,'东翼',102.329,159.613,14,XEAST,-90,skip=[*range(3),11,12,13],start=62)
   else:
    add_row(5,lv,'南翼',XWEST,-210.516,10,120.123,180)
    add_row(5,lv,'南翼',-237.559,-210.516,6,138.108,0,start=10)
    add_row(5,lv,'北翼',XWEST,-195.121,14,177.551,0,start=16,shots={(1,7):109,(2,6):112})
    add_row(5,lv,'北翼',-237.559,-210.516,6,159.542,180,start=30)
    if lv:add_row(5,lv,'西翼',120.123,177.551,14,XWEST,90,skip=[*range(3),11,12,13],start=36)
  cam('113 含章楼内廊' if b==4 else '114 毓秀苑内廊',(a if b==4 else c,ys if b==4 else yn,height(3)+1.597),(d,ys-.477 if b==4 else yn+.577,height(3)+1.405),21.4)
