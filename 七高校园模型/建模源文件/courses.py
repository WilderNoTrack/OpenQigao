"""Build optional eye-height paths from the same samples used for walkability checks.
Each route is checked once more after splicing, including changes in direction and joins.
No recording of an individual's movements is used.
"""
import numpy as np
from math import dist
def courses(pool):
 result=[]
 def part(key):
  assert key in pool,key
  return pool[key].tolist()
 def mid(key):return part(key+' +0.000')
 def route(title,frames,*legs):
  line=[]
  for leg in legs:
   if not leg:continue
   for point in leg:
    if not line:line.append(point);continue
    last=line[-1];d=dist(last,point)
    if d<.003:continue
    if d>.432 and abs(last[2]-point[2])<.035:
     line.extend(np.linspace(last,point,int(d/.277)+2).tolist()[1:-1])
    line.append(point)
  result.append(dict(label=title,frames=frames,points=np.round(line,4).tolist()))
 hall=lambda j:part('体育馆 门厅、走廊和内门 '+str(j))
 def corridor(a,b):
  k=hall(2)[0]
  # Values from the sampled interior cross-passages, in world coordinates.
  return [[k[0],a,k[2]],[k[0],b,k[2]]]
 gate=mid('体育馆 球场侧门')
 route('体育馆 · 球场侧门至场内',[73,74,69,17,18],[[gate[0][0],gate[0][1]-1.29,gate[0][2]]],gate,hall(1),corridor(hall(1)[-1][1],hall(3)[0][1]),hall(3))
 west=mid('体育馆 西门')[:-1]
 route('体育馆 · 西门至球场北侧',[75,91,92,93],west,corridor(west[-1][1],hall(4)[0][1]),hall(4))
 court=part('双苑转角')
 route('宿舍 · 从前场走进毓秀苑',[22,76,86,23],court[:1+min(range(len(court)),key=lambda i:abs(court[i][1]-court[-1][1]))][::-1],mid('毓秀苑 门口'))
 route('宿舍 · 从前场走进含章楼',[54,77,87,88],part('进入前场'),court[-35:],mid('含章楼 门口'))
 route('宿舍 · 从毓秀苑望向含章楼',[85],court,mid('含章楼 门口'))
 route('红旗连锁 · 石板路与收银区',[78,94,79,95],mid('红旗连锁 石板路')[:-1],mid('红旗连锁 入店'))
 route('舞东风 · 沿弯道进入店内',[80,96,89,99],mid('舞东风 弧形步道'),mid('舞东风 入店'))
 for name,idx in [('芙蓉书院',[81,82,7,9]),('墨池书院',[83,62,11]),('子云书院',[84,63,10,65])]:
  legs=[]
  for level in range(1,5):
   h=name+' %d 层 '%level
   band=part(name+' 第%d层走廊至楼梯'%level)
   up=mid(h+'上行梯段 偏移')
   down=mid(h+'折返梯段 偏移')
   turn=part(name+' 第%d处半层转角'%level)
   left=[up[0][0],band[0][1],band[0][2]]
   if level==1:legs.append(band[:7])
   sign=1 if up[1][1]>up[0][1] else -1
   low=[up[0][0],up[0][1]-sign*.221,left[2]]
   legs.extend([[left,low],up,turn,down,[[down[-1][0],left[1],down[-1][2]]]])
  legs.append(part(name+' 第5层走廊至楼梯')[15::-1])
  route(name+' · 从一层到五层',idx,*legs)
 route('知辛堂 · 一层餐厅入口',[25,26],part('知辛堂 东侧首层 -1.181'))
 route('知辛堂 · 二层室外楼梯',[25],part('知辛堂 二层室外楼梯'))
 route('知辛堂 · 中庭上楼',[97],part('知辛堂 第1层梯段')[:-14],part('知辛堂 第2层梯段'))
 route('博雅楼 · 走进西门',[98,19,20,21],part('博雅楼 西门前台阶'))
 import geometry,json
 from walkdesign import academy_paths
 rooms=json.loads((geometry.build/'rooms.json').read_text('utf8'))
 for title,frames,leg in academy_paths(rooms):route(title,frames,leg)
 from dormpaths import routes as dorm_paths
 for title,frames,leg in dorm_paths(rooms):route(title,frames,leg)
 return result
