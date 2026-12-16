"""Metric route centre lines shared between the guide and independent ground tests."""
from math import pi,sin,cos,dist
def flat(z,xy):return [[x,y,z] for x,y in xy]
def passages(j):
 # North approach, eastern branch onto Ziyun's portal and southern dog-leg beside the stair.
 f=[(-293.8,-5.627),(-288.22,-5.627),(-287.168,-5.747),(-287.044,-6.42),(-287.044,-16.566),(-287.044,-18.11)]
 z=[(-287.044,-18.11),(-271.68,-18.11),(-270.81,-17.655),(-270.81,-12.232),(-270.623,-11.488),(-269.931,-11.433),(-260.121,-11.433)]
 m=[(-287.044,-18.11),(-287.044,-33.672),(-287.246,-34.817),(-287.771,-35.161),(-290.37,-35.161),(-291.097,-35.773),(-291.097,-47.064),(-291.356,-47.827),(-292.381,-47.867),(-299.887,-47.867)]
 h=.34+4.17*j
 return [flat(h,p) for p in [f,z,m]]
def academy_paths(rooms):
 f,z,m=passages(1)
 yield '二楼连廊 · 芙蓉到子云',[100,101,10],f+z[1:]
 f,z,m=passages(2)
 yield '三楼连廊 · 子云到墨池',[101,102,83],z[::-1]+m[1:]
 f,z,m=passages(3)
 yield '四楼露台 · 芙蓉到墨池',[103,104,62],f+m[1:]
 yield '四楼露台 · 从花窗到子云',[104,103,10],z
 def get(block,suffix):
  return next(k for k in rooms if k['kind']=='教室' and k['block']==block and k['id'].endswith(suffix))
 a=get(1,'北排·1F·03')
 yield '芙蓉书院 · 从楼梯口到教室',[9,8],flat(.34,[(-290.874,21.59),(-299.85,21.59)])+a['walk']
 a=get(3,'横翼·3F·13')
 yield '子云书院 · 从内院到横翼教室',[105,10],flat(8.68,[(-264.452,-11.432),(-232.122,-11.432),(-231.244,-11.589),(-231.244,-12.763)])+a['walk']
def academy_check():
 for j in [1,2,3]:
  for k,leg in enumerate(passages(j)):yield f'三院 {j+1}F·段{k+1}',leg
 for block,x,y,w,d,az in [(1,-311.4,7.91,54.27,47.38,1),(2,-311.4,-61.26,55.71,47.02,1),(3,-247.21,-25.51,52.96,48.36,-1)]:
  north=d/2-11.46+1.36;east=w/2-3.06;west=-w/2+10.46
  pts=[(east,north),(east,-north),(west,-north),(west,north),(east,north)]
  for j in range(5):
   for k in range(4):
    line=flat(.34+4.17*j,[(x+u*az,y+v*az) for u,v in pts[k:k+2]])
    if k==0 and j==0:
     # The granite entrance sits four centimetres above the adjacent hall.
     for m,(a,b,t) in enumerate(zip([north,north-1.36,-north+1.36], [north-1.36,-north+1.36,-north], [.34,.38,.34])):
      e=.017
      yield f'院内环线 {block}·1F·门厅{m}',flat(t,[(x+east*az,y+v*az) for v in (a-e,b+e)])
    else:yield f'院内环线 {block}·{j+1}F·段{k+1}',line
