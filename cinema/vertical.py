"""9:16 camera plan for a thirty-second companion. All clock references are the world time from the feature."""
import copy,sys,math,json
import story as wide
from story import key
import numpy as np
root=wide.root
cuts=[]
def stage(index,length,range_,focal,start_clock=None,knots=None,delta=(0,0),extras=None):
    s=copy.deepcopy(wide.cuts[index-1])
    s['main_index']=index
    s['range']=range_;s['focal']=focal;s['delta']=delta
    s['clock']=s['start']+range_[0]*(s['end']-s['start']) if start_clock is None else start_clock
    s['start']=cuts[-1]['end'] if cuts else 0.
    s['end']=s['start']+length
    if knots:s['knots']=knots
    if extras:s['extras'].update(extras)
    cuts.append(s)
stage(2,3.,(0.,1.),1.,4.5,[
 (0.,key([-185.26,1.022,107.55],[-182.14,1.86,93.83],19.84,13.82,-.46)),
 (.55,key([-182.52,1.484,105.18],[-182.045,1.876,93.63],16.69,11.36)),
 (1.,key([-181.36,3.78,103.18],[-182.006,3.79,93.68],13.88,14.34,.24))],extras={'dof':.08})
stage(2,3.,(.503,.946),.789,9.8,delta=(0.,.026))
stage(4,1.5,(.315,.665),.712,19.7,delta=(-.048,.006))
stage(5,1.5,(.186,.861),.747,24.2,delta=(.012,.017))
stage(6,3.,(0.,1.),1.,27.0,[
 (0.,key([-314.093,1.535,-29.811],[-313.82,1.159,-29.694],14.96,.47,-.6)),
 (.33,key([-314.19,1.568,-29.789],[-313.79,1.204,-29.668],17.13,.536)),
 (.65,key([-314.423,1.644,-29.266],[-312.26,1.527,-28.626],17.2,2.447)),
 (1.,key([-314.389,1.771,-28.582],[-307.59,1.975,-26.949],13.25,6.8))],extras={'dof':.266})
stage(7,1.5,(.21,.71),.78,32.7,delta=(.069,-.068))
stage(10,3.,(.099,.861),.744,42.66,delta=(-.015,.012))
stage(12,1.5,(0.,.50),1.135,51.,delta=(.018,-.01))
stage(14,1.5,(.445,.864),.741,60.1,delta=(.031,-.087))
stage(15,3.,(.013,.662),.83,64.57,delta=(0.,.046))
stage(1,3.,(.165,.955),.718,.739,delta=(.034,.024))
stage(21,4.5,(0.,1.),.647,90.,delta=(0.,.054))
assert abs(cuts[-1]['end']-30.)<.01

def pose(c,q):
    a,b=c['range']; v=a+q*(b-a)
    r=wide.pose(c,v)
    r[6]*=c['focal']
    d=np.array(r[3:6])
    lateral=np.cross(d,np.array([0.,1.,0.]))
    d+=lateral/np.linalg.norm(lateral)*c["delta"][0]
    d[1]+=c["delta"][1]
    r[3:6]=list(d/np.linalg.norm(d))
    dt=c['end']-c['start']
    r[9]=round(c['clock']+q*dt,7)
    return r
def compile(root,ids=None,fps=60,mode='pilot',samples=1,shutter=.51):
    output=[]
    for i,c in enumerate(cuts):
        if ids and c['name'] not in ids and str(i+1) not in ids:continue
        count=round((c['end']-c['start'])*fps)
        qs=[.03,.32,.57,.95] if mode=='pilot' else [(j+.5+((s+.5)/samples-.5)*shutter)/count for j in range(count) for s in range(samples)]
        seq=[pose(c,t) for t in qs]
        output.append(dict(c,index=i+1,seq=seq))
    (root/'film'/'path.json').write_text(json.dumps(output,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    return output
if __name__=='__main__':
    data=compile(root,sys.argv[1].split(',') if len(sys.argv)>1 else [])
    print('VERTICAL',len(data),'shots')
