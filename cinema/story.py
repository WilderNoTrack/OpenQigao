"""七高 · 朝夕    Coordinates in metres, Godot +Y up, north -Z. One bar is 3 seconds."""
import pathlib,numpy as np,math,json,sys
from scipy.interpolate import CubicSpline,PchipInterpolator
root=pathlib.Path(__file__).resolve().parent
tour=json.loads((root/'film/data/tour.json').read_text(encoding="utf8"))
def key(pos,target,mm=32,focus=0,roll=0):
    return list(pos)+list(target)+[mm,focus,roll]
def arr(v):return np.asarray(v,dtype=float)
def spot(i,x=0,y=0,z=0,aim=13,dx=0,dy=0,dz=0,mm=None,focus=0,roll=0):
    n,p,d,lens,_,_=tour['spots'][i-1]
    return key(arr(p)+[x,y,z],arr(p)+arr(d)*aim+[dx,dy,dz],mm or lens,focus,roll)
cuts=[]
def add(end,name,title,sun,keys,m=None,**props):
    start=cuts[-1]['end'] if cuts else 0
    knots=keys if type(keys[0])==tuple else [(i/(len(keys)-1),k) for i,k in enumerate(keys)]
    cuts.append(dict(name=name,title=title,start=start,end=end,sun=sun,knots=knots,extras=props,ease=.27 if m is None else m))
add(4.5,'pond','曦园初醒',3,[
    key([-211.28,.455,-101.21],[-215.35,.92,-100.22],22.5,5.1),
    key([-214.09,.64,-100.499],[-219.9,.872,-99.7],21.4,7.7),
    key([-216.81,.84,-100.154],[-224.16,1.72,-99.5],22.,11.4),
    key([-219.39,1.266,-99.922],[-235.29,2.76,-98.61],25.,19.3)],m=.16,dof=.065,fog=.00195)
add(15,'arrival','盛安街 · 校名石至明德楼',3,[
    (0,key([-186.93,1.08,102.52],[-182.73,1.58,93.8],43,9.6,-1.2)),
    (.17,key([-183.99,1.47,101.72],[-182.33,1.68,93.7],41,8.1,-.45)),
    (.298,key([-182.72,2.78,99.42],[-182.48,3.76,85.4],35,24)),
    (.44,key([-182.43,5.37,93.8],[-182.62,10.96,-17.],31.2,40,.1)),
    (.61,key([-182.55,6.4,79.6],[-182.6,11.7,-17.],30.2,55,0)),
    (.8,key([-182.61,4.35,55.8],[-182.6,10.42,-13.8],28,40,0)),
    (1,key([-182.61,2.68,31.92],[-182.6,10.97,-13.8],27.7,26,0))],m=.05,dof=.092,fog=.00117,shade=150)
add(18,'arch','明德楼 · 拱窗',0,[
    key([-174.,5.68,10.4],[-182.6,14.85,-14.6],45,23,-.48),
    key([-179.06,8.77,8.85],[-182.6,16.62,-14.6],47,25,0)],shade=96)
add(24,'college','芙蓉书院 · 中庭',0,[
    key([-261.45,1.46,-9.5],[-277.49,7.16,-10.2],27,17,-1),
    key([-266.9,2.3,-11.02],[-279.66,6.07,-10.2],24.5,13,.1),
    key([-275.42,1.98,-10.48],[-285.27,4.13,-8.4],22.,13,1.25),
    key([-291.48,1.91,-7.72],[-304.92,3.02,-7.24],23,11,0)],m=.07,shade=94)
add(27,'gallery','教学楼 · 上层外廊',0,[
    spot(9,-1.1,-.37,.34,14,0,.45,0,mm=23,focus=9),
    spot(9,4.,.15,-.08,14,3,.06,-.21,mm=23,focus=8)],m=.0,shade=81)
add(31.5,'lesson','教室 · 桌上的夏天',0,[
    (0,key([-314.165,1.489,-29.836],[-313.812,1.165,-29.681],44,.511,.08)),
    (.322,key([-314.28,1.441,-29.794],[-313.78,1.188,-29.649],44,.567)),
    (.62,key([-314.476,1.61,-29.482],[-312.269,1.377,-28.56],33,2.46)),
    (1,key([-314.41,1.919,-29.044],[-307.59,2.12,-26.466],25.,6.8))],dof=.334,shade=67)
add(36,'library','墨池图书馆 · 书墙',0,[
    spot(56,-.29,.24,.472,aim=7,dx=-.3,dy=-.3,dz=-.15,mm=26,focus=6.8),
    spot(56,.16,.488,-.256,aim=6.5,dy=.229,dz=-.43,mm=23.4,focus=6.5),
    spot(56,.28,.83,-1.58,aim=7,dx=.18,dy=.54,dz=-.49,mm=24,focus=6.2)],dof=.135,shade=65)
add(39,'courtyard','水庭与花台',0,[
    spot(12,-.35,-.43,1.16,aim=7,dx=.74,dy=-.24,dz=.34,mm=24.5,focus=6.4),
    spot(12,-.38,.52,-.55,aim=8,dx=-.3,dy=.55,mm=23,focus=7.7)],shade=66)
add(42,'atrium','天井与桁架',0,[
    spot(4,.64,-3.8,1.36,aim=13,dy=2.17,mm=19.8,roll=-.62),
    spot(4,1.5,2.82,-1.2,aim=13,dy=2.53,mm=21,roll=0)],shade=82)
add(48,'track','田径场 · 直道',0,[
    key([42.6,.38,32.72],[42.8,1.86,-33.],29,16,1.2),
    key([42.54,1.27,10.47],[41.52,2.59,-51.3],27,29,.76),
    key([42.17,3.16,-9.5],[25.2,3.3,-63.7],25,52,-1.6),
    key([36.84,10.62,-34.22],[-4.76,3.19,-62.65],24,78,-2.75)],m=.0,dof=.046,shade=175)
add(51,'hoops','球场 · 盛夏',0,[spot(16,-4.7,-.6,1.44,aim=19,dy=.26,mm=36,roll=-1.6),spot(16,2.22,.07,-1.97,aim=22,dy=.24,mm=34,roll=.32)],m=.02,shade=143)
add(54,'bounce','体育馆 · 回响',0,[
    key([-76.66,1.15,-110.2],[-73.38,1.33,-106.22],41,4.84),
    key([-75.01,1.21,-110.08],[-71.72,1.265,-107.01],39,4.2)],dof=.238,shade=91)
add(58.5,'hall','体育馆 · 灯与看台',0,[
    spot(17,2.48,-.9,1.3,aim=20,dx=1.16,dy=-.5,mm=24,roll=1.4),
    spot(17,-2.97,1.42,-.44,aim=21,dx=-1,dy=-.9,mm=21,roll=-1.14)],shade=117)
add(64.5,'air','越过操场望向三座书院',1,[
    key([27.8,143.3,-32.98],[-125.45,3.,-46.2],36.36,184.,-1.26),
    key([-14.7,122.1,5.97],[-154.25,3.,-37.8],35.47,182.,-.46),
    key([-60.48,92.44,42.79],[-184.5,2.7,-22.29],37.71,154.,0)],m=.09,fog=.000461,shade=440)
add(70.5,'trees','西门 · 林荫大道',1,[
    key([-341.8,1.013,-51.6],[-314.2,2.95,-51.22],40,18,.3),
    key([-333.2,1.88,-51.39],[-310.,2.29,-51.41],35,25,0),
    key([-322.,2.18,-51.99],[-292.,2.55,-50.75],34,23,-.51)],m=.03,dof=.138,fog=.00152,shade=159)
add(73.5,'shop1','红旗连锁',1,[
    spot(78,.33,-.28,1.51,aim=11,dy=.16,dz=-.55,mm=28,focus=11.2),
    spot(78,1.58,.02,-.7,aim=11,dx=.42,dz=-.79,mm=29,focus=10.1)],m=.14,dof=.134,shade=107)
add(76.5,'shop2','舞东风',1,[
    spot(80,-.62,-.21,-.611,aim=11,dz=.863,mm=32,focus=11.4),
    spot(80,-2.17,.18,1.798,aim=10.8,dx=.24,dz=1.478,mm=31.1,focus=9.4)],m=.14,shade=106,dof=.144)
add(81,'dorms','毓秀苑与含章楼',1,[
    spot(76,-.69,-2.72,-4.05,aim=26,dy=-1.94,mm=24.4,focus=22,roll=-.9),
    spot(76,1.3,1.42,-2.77,aim=28,dy=1.4,mm=24.2,focus=29,roll=.34),
    spot(76,3.84,5.47,-2.04,aim=29,dy=1.74,mm=24,focus=34,roll=0)],shade=146)
add(85.5,'waters','曦园 · 窗与檐',1,[
    spot(29,-.83,-1.37,.04,aim=10,dy=-1.53,dz=.81,mm=33,focus=5.4),
    spot(29,.28,-.61,-.34,aim=10,dy=-.7,mm=31,focus=9.3),
    spot(29,1.68,.04,-.43,aim=10,dy=.01,dz=-.12,mm=34,focus=11.8)],dof=.19,shade=126)
add(90,'lamps','晚自习前',2,[
    spot(51,1.77,-.18,1.74,aim=16,dy=.51,mm=30,focus=16),
    spot(51,.48,.68,-2.87,aim=16,dx=.42,dy=1.48,mm=28,focus=13)],dof=.194,shade=83)
add(96,'coda','明德楼 · 暮色',2,[
    key([-182.6,3.77,35.],[-182.6,10.75,-14.53],32,51),
    key([-182.6,6.72,53.1],[-182.6,10.61,-14.53],34.,65),
    key([-182.6,10.14,66.4],[-182.6,10.59,-14.53],36.,79)],m=.78,shade=171)

def pose(c,q):
    a=c['ease']
    q=np.clip(q,0.,1.)
    u=q-a*math.sin(q*math.tau)/math.tau
    if c["name"]=='coda':u=1-(1-q)**1.85
    ts,values=zip(*c['knots'])
    values=np.float64(values)
    # Camera and subject splines stay independent. Interpolate unit directions to keep lifts smooth.
    values[:,3:6]-=values[:,:3]
    values[:,3:6]/=np.linalg.norm(values[:,3:6],axis=1)[:,None]
    if len(ts)>2:
        r=CubicSpline(ts,values,bc_type='natural')(u)
        r[1]=PchipInterpolator(ts,values[:,1])(u)
        r[7]=PchipInterpolator(ts,values[:,7])(u)
    else:r=values[0]*(1-u)+values[1]*u
    if min(r[7],r[6])<0:raise ValueError(c['name'])
    return np.round(np.r_[r,c['start']+q*(c['end']-c['start'])],7).tolist()

def compile(root,ids=None,fps=24,mode='pilot',samples=1,shutter=.51):
    output=[]
    for i,c in enumerate(cuts):
        if ids and c['name'] not in ids and str(i+1) not in ids:continue
        count=round((c['end']-c['start'])*fps)
        if mode=='pilot':phase=[.005,.50,.995]
        elif mode=='focus':phase=[.015,.18,.32,.46,.59,.72,.85,.995]
        elif mode=='hero':phase=[.47]
        elif mode=='render':phase=[(j+.5+((s+.5)/samples-.5)*shutter)/count for j in range(count) for s in range(samples)]
        else:phase=[(j+.5)/count for j in range(count)]
        seq=[pose(c,t) for t in phase]
        output.append(dict(c,index=i+1,seq=seq))
    (root/'film'/'path.json').write_text(json.dumps(output,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    return output
if __name__=='__main__':
    (root/'shotlist.json').write_text(json.dumps(cuts,ensure_ascii=False,indent=2),encoding="utf8")
    data=compile(root,sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='all' else [],int(sys.argv[3]) if len(sys.argv)>3 else 24,sys.argv[1] if len(sys.argv)>1 else 'pilot',int(sys.argv[4]) if len(sys.argv)>4 else 1)
    print('SHOTS',len(data),'FRAMES',sum(len(shot['seq'])for shot in data))
