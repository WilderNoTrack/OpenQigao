"""Datum, stair profiles, paths and room addressing for the two dorms."""
from residences import TOP,FL,WATER,GY,GX,HZ,YY,XWEST,XEAST
from math import dist
def height(lv):return TOP if lv==0 else WATER+FL*(lv-1)
SC={4:(-171.921,112.721,1),5:(-202.268,167.238,-1)}
NSTEP=12
HALF=.814
S_RUN=4.041
DEPTH=6.755
XHALF=1.597
WINGS={
 4:('含章楼',111.326,150.67,-136.346,-179.263,-192.411,-129.29),
 5:('毓秀苑',129.12,168.546,-239.343,-211.894,-196.374,-246.829)}
def climb(b,lv):
 x0,y0,s=SC[b]
 lo=height(lv);hi=height(lv+1)
 y=WINGS[b][1 if b==4 else 2]
 h=(hi-lo)*.5
 a=x0-s*HALF;d=x0+s*HALF
 path=[[a,y,lo],[a,y0-s*.138,lo]]
 path+=[[a,y0+s*S_RUN*(i+.5)/NSTEP,lo+(i+1)*h/NSTEP] for i in range(NSTEP)]
 path.extend([[a,y0+s*(S_RUN+.266),lo+h],[a,y0+s*(S_RUN+1.17),lo+h],[d,y0+s*(S_RUN+1.17),lo+h],[d,y0+s*(S_RUN+.266),lo+h]])
 path+=[[d,y0+s*S_RUN*(1-(i+.5)/NSTEP),lo+h+(i+1)*h/NSTEP] for i in range(NSTEP)]
 path+=[[d,y0-s*.178,hi],[d,y,hi]]
 return path
def line(lv,pts):return [[x,y,height(lv)] for x,y in pts]
def hall_route(b):
 if b==4:return line(0,[(GX+2.865,HZ),(GX+3.031,HZ-.68),(-167.648,121.652),(-167.45,111.326)])
 return line(0,[(YY,GY+2.91),(YY,GY+4.952),(-203.239,147.073),(-205.538,147.048),(-205.538,149.379),(-207.838,149.481),(-207.838,168.546)])
def routes(rooms):
 for b,shot in [(4,110),(5,109)]:
  n,ys,yn,x,a,c,d=WINGS[b]
  h=1 if b==4 else 2
  # From the back of the public lobby, climb one storey and turn into a real bedroom.
  direction=1 if b==4 else -1
  room=min([r for r in rooms if r['block']==b and r['level']==2 and r['id'].startswith(n+('南翼' if b==4 else '北翼')) and (r['center'][1]-WINGS[b][h])*direction<0],key=lambda r:abs(r['center'][0]-(-154.8 if b==4 else -220.82)))
  new=hall_route(b)+climb(b,0)+line(1,[(room['walk'][0][0],WINGS[b][h])])+room['walk']
  yield n+' · 从门厅上楼进寝室',[shot,113 if b==4 else 114,23],new
  path=[]
  for lv in range(5):path+=climb(b,lv)
  yield n+' · 沿双跑梯到六楼',[115 if b==4 else 116,shot],path
  p=6-3
  leg=line(p,[(a,ys),(x,ys),(x,yn),(c,yn)])
  yield n+' · 从南翼到北翼',[113 if b==4 else 114,shot],leg
def core_check():
 for b in (4,5):
  n,ys,yn,x,a,c,d=WINGS[b]
  yield n+' · 首层入口',hall_route(b)
  for lv in range(6):
   for i,pts in enumerate([[(a,ys),(d,ys)],[(c,yn),(d,yn)],[(x,ys),(x,yn)]]):
    yield n+f'·{lv+1}层通廊 {i+1}',line(lv,pts)
   if lv<5:yield n+f'·{lv+1}层楼梯',climb(b,lv)
