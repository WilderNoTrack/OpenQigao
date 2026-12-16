"""Assemble or preview the model. See README for a Windows command."""
from geometry import *
import palette as colors
from central import mingde,gezhi
from avenue import gate,connector
from flora import plant
from academy import academies
from library import library
from sports import athletics,gym
from culture import boya
from living import dorms, international, canteen
from garden import gardens
from siteplan import site
from interiors import museum, stepped
from accents import accents
from addition import final_details
def make():
 mingde();gezhi();gate();connector();academies();library();athletics();gym();boya();dorms();international();canteen();gardens()
 site()
 museum();stepped();accents();final_details()
 group('21 沙盘衬底')
 material('studio','CED5D6',.97)
 with mesh('影棚地面 · 可隐藏',lod='blender'):slab('studio',-36000,-36000,36000,36000,-4.41)
 cam('01 七高全景', (120,-508,438),(-160,30,4),40,shift=-.05)
 cam('33 校园总平面',(-150,61,730),(-150,61,0),40,ortho=632)
 cam('34 北侧鸟瞰',(-19,568,377),(-150,59,4),34)
 cam('35 从运动场望向教学区',(59,27,166),(-196,26,8),27)
 cam('36 盛安街上空',(-239,-251,135),(-168,26,5),35)
 cam('37 三大书院与连桥',(-198,-101,87),(-289,-24,9.7),32)
 if '--bare' not in sys.argv:
  plant()
  from roomkit import ROOMS
  from plant_audit import trim
  trim(ROOMS)
 for n,c in enumerate(json.loads(Path(__file__).with_name("cameras.json").read_text("utf8")),38):
  c['name']=str(n)+' '+c['name'];cameras.append(c)
 cameras.extend(json.loads(Path(__file__).with_name('doorcams.json').read_text('utf8')))
 from roomkit import save_index
 from skywalks import academy_views
 academy_views()
 save_index()
 cameras.sort(key=lambda x:int(x['name'].split(' ')[0]))
 assert [int(k['name'].split(' ')[0]) for k in cameras]==list(range(1,len(cameras)+1))
 finish()
if __name__=='__main__':make()
