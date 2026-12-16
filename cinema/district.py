"""Aerial-only set extensions. Approximate urban silhouettes surrounding the surveyed parcel.
The 3-D camera sees across Sheng'an Street and the greenway. No facade in the campus model is replaced."""
import math,json,random
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
rng=random.Random(629822)
u=rng.uniform
pick=rng.choice
blocks=[];roofs=[];trees=[]
def box(x,y,z,w,d,h,tone,angle=0):
    blocks.append([round(float(q),3) for q in (x,z+h*.5,-y,w,h,d,math.radians(angle))]+[tone])
def place(x,y,z,w,d,h,shade,theta=0):
    yaw=math.radians(theta);cx=math.cos(yaw);sy=math.sin(yaw)
    def part(a,b,c,i,j,k,col):
        box(x+a*cx-b*sy,y+a*sy+b*cx,z+c,i,j,k,col,theta)
    return part
def tree(x,y,h=11,r=4,near=False,z=-.23):
    trees.append([round(float(q),3) for q in (x,z,-y,r/4.3,h/10.45,u(0,6.28))]+[int(near)])
def row(x1,y1,x2,y2,n,h,r,dist,near=False,z=-.18):
    for t in np.linspace(0,1,n):
        tree(x1*(1-t)+x2*t+u(-dist,dist),y1*(1-t)+y2*t+u(-dist,dist),h*u(.81,1.22),r*u(.81,1.2),near,z)
def park(x1,y1,x2,y2,n,h,r,near=False):
    for i in range(n):
        tree(u(x1,x2),u(y1,y2),h*u(.59,1.32),r*u(.74,1.29),near)
def hip(x,y,w,d,z):
    # Four pitched faces and ridge.
    points=np.float64([[-w*.5,-d*.5,0],[w*.5,-d*.5,0],[w*.5,d*.5,0],[-w*.5,d*.5,0]])
    ridge=np.float64([[-1,0,1],[1,0,1]]) if w>d else np.float64([[0,-1,1],[0,1,1]])
    ridge[:,:2]*=max(0,abs(w-d)*.5);ridge[:,2]*=min(w,d)*.145
    points=np.concatenate((points,ridge))+[x,y,z]
    ids=[(0,1,5),(0,5,4),(1,2,5),(2,3,4),(2,4,5),(3,0,4)] if w>d else [(0,1,4),(1,2,5),(1,5,4),(2,3,5),(3,0,4),(3,4,5)]
    for tri in ids:
        roofs.append([*[np.round([a,c,-b],3).tolist() for a,b,c in points[list(tri)]],pick(['635e5d','605f5b','666461'])])
def office(x,y,w,d,count,style=0):
    height=3.47*count
    ivory=pick(['e3dacf','e6dfd4','dfddda','dfd4be'])
    p=place(x,y,-.26,w,d,height,ivory)
    p(0,0,0,w,d,height,'cca593' if style==0 else 'd8cfc3')
    for side,l,a in [(0,w,d),(1,d,w)]:
        m=round(l/3.5);step=(l-.86)/m
        def piece(s,t,v,ww,dd,hh,c):
            if side:p(t,s,v,dd,ww,hh,c)
            else:p(s,t,v,ww,dd,hh,c)
        for sign in (-1,1):
            k=sign*a*.5
            for j in range(m):
                u=-l*.5+.43+(j+.5)*step
                piece(u-step*.48,k,.1,.36,.54,height-.1,ivory)
                for f in range(count):
                    z=3.47*f
                    shade=pick(['486071','384751','5e696b','35424e','3b474e'])
                    piece(u,k+.04*sign,z+1.01,step*(.626 if style==0 else .897),.125,2.07,shade)
                    if style==0:piece(u,k+.12*sign,z+1.02,.081,.105,2.18,'b4b5b3')
                if style==0 and j%3==0:piece(u-step*.42,k,.18,.79,.49,height-.2,'e1d5c4')
            for i in range(1,count+1):
                piece(0,k,3.47*i-.12,l+.13,.42,.24,'efebe4')
    p(0,0,height-.45,w+.93,d+.93,.64,'f6f2ed')
    if style==0:hip(x,y,w+1,d+1,height-.034)
    else:
        p(0,0,height+.21,w-.63,d-.65,.18,'827d78')
        for j in range(4):
            p(u2(-w*.31,w*.31),u2(-d*.31,d*.31),height+.25,3.31,2.2,1.23,'b0afab')
            p(0,0,height+.27,w*.25,d*.27,2.37,ivory)
def u2(a,b):return rng.uniform(a,b)
def tower(x,y,w,d,floors,typ=0,theta=0):
    h=3.08*floors
    cream=pick(['d9c4aa','ccb599','d5c2ae','c6b39b']) if not typ else pick(['e0ded3','ced2cd','dedfd7'])
    p=place(x,y,-.5,w,d,h,cream,theta)
    p(0,0,0,w,d,h,'887867' if not typ else '596167')
    # Recessed balconies on the eastern side. Other sides are visible through intervening towers.
    for axis,l,k in [(0,d,w),(1,w,d)]:
        def part(a,b,c,i,j,q,tone):
            if axis:p(a,b,c,i,j,q,tone)
            else:p(b,a,c,j,i,q,tone)
        for side in ([1] if not axis else (1,-1)):
            edge=side*k/2
            n=max(2,round(l/5.0));step=l/n
            for j in range(n):
                u=-l/2+(j+.5)*step
                col=pick(['39424c','404957','3c4550','5b6161','42464f'])
                part(u,edge+.08*side,1,step-.37,.32,h-1,col)
                shade=j%3==0
                part(u+step*.45,edge+.61*side,.13,.63 if typ else 1.26,1.26,h,cream)
                if shade:part(u-.35,edge+.55*side,.12,.4,.61,h,'ada697')
                for f in range(floors):
                    z=f*3.08+.47
                    part(u,edge+.37*side,z,step-.32,1.23,.59 if typ else .84,cream if shade or not typ else 'afb4af')
                    if rng.random()>.65:part(u-.34,edge+.36*side,z+.72,step*.42,.5,1.76,pick(['828886','6a7475','5a646d']))
            for j in (-1,1):part(j*(l/2-.46),edge+.37*side,.07,1.1,1.35,h,cream)
    p(0,0,h,w+1,d+1,.52,'a1988f')
    p(0,-d*.18,h,w*.5,d*.35,2.78,'afa393')
box(-350,-40,-3.34,1900,1960,2.925,'43563b')
# The neighbouring building masses have been back-projected at the measured eaves.
box(-233,-216,-.599,204,175,.28,'afa99d')
box(-144,-174,-.51,59,92,.193,'70a046')
office(-184.5,-156,15,44,5)
office(-207.4,-139.65,32,13.72,5)
office(-207.4,-173.81,32.06,10.76,5)
box(-207.5,-155.8,16.65,33.2,22.96,.23,'bbbebd')
for i in range(16):box(-223.3+i*2.118,-155.8,16.89,.128,22.26,.12,'eeeeef')
office(-230.25,-165.83,13.65,66,5)
office(-266.55,-139.72,50.26,13.68,4)
office(-267.52,-185.69,62,13.92,4)
office(-241,-218,14.33,50.59,4)
office(-276.6,-237.14,57.01,12.77,4)
office(-276.6,-211.48,57.01,12.47,4)
office(-331,-209,15,66.11,5,1)
office(-303.22,-268,48.45,20,7,1)
office(-332.21,-270.38,17,46,7,1)
office(-253.9,-278.13,61.54,23,6,1)
office(-222.22,-254,21.31,72.18,6,1)
office(-160,-239,21,71,5,1)
office(-122,-229,56.,20,3,1)
box(-335,-151,-.59,48.,42,.38,'b76551')
for i in range(2):
    box(-335,-141-20*i,-.215,35.,17,.074,'619579')
    for s in (-1,1):box(-335+s*12.2,-141-20*i,-.132,2.7,7.68,.03,'e3b86a')
# Main streets, north-south green corridor, elevated path in the far treeline.
box(-370.3,-118.5,-.63,735,16.5,.38,'575e61')
box(-368.6,25,-.68,16.7,892,.4,'555b62')
box(-310,-362,-.61,795,27,.369,'555e65')
box(-429,0,4,4,513,1.6,'c06847')
for j in range(29):
    box(-429,j*18.-250.,-.5,.97,.96,5.1,'a68e77')
    box(-429,j*18.-250.,5.63,4.27,17.93,.12,'db9062')
box(-112.66,-255,-.58,11.71,257,.29,'525964')
for j in range(8):
    col=pick(['f1efeb','f6eee3','525967','f1efeb','303842','745e53'])
    x=pick([-205,-214,-191,-235,-134,-145,-152,-208])+u(-2,2);y=pick([-115.9,-122.6])
    box(x,y,.07,4.06,1.91,1.04,col)
    box(x+.1,y,1.05,2.37,1.71,.46,'747e86')
    box(x+.05,y,1.51,1.96,1.62,.084,col)

# Residential wings modelled in three staggered ranks. They stay behind the school.
for i,y in enumerate([-312,-237,-185,-80,-31,22,78,132,189,244,298]):
    tower(-493.5+.082*y,y,21.5,36.5,29 if i>2 else 26,1 if i>2 else 0,4.67)
for y in range(-340,320,73):
    tower(-590+u(-20,20),y,24,39.,rng.randint(19,30),0,5.)
for x in range(-498,-140,69):
    tower(x,-410+u(-12,12),40.,22.1,rng.randint(24,32),0)
for x in range(-720,-245,104):
    tower(x,-550+u(-26,26),32.,23.3,21,0)
# Leaf placement matches the visible belts. Finer meshes are reserved for the court.
row(-357,-129.,-75,-129.,44,8.65,3.84,.54,True)
row(-381,-132.,-381,285.,61,12.8,4.73,1.23)
park(-428,-182,-383,269,474,14.54,5.38)
park(-475,-157,-435,289,351,16.3,6.11)
park(-475,-365,-355,-155,300,14.82,6.13)
park(-639,-365,-521,275,362,15.8,6.3)
park(-371,-390,-156,-302,224,13.52,5.04)
park(-310,-201,-258,-156,24,8.7,3.18)
row(-119,-195,-118,-134,12,8.42,3.12,.24)
row(-173,-194,-120,-193,9,7.44,3.2,.41)
row(-213,-213,-101,-210,19,12.53,4.63,.54)
row(-169,-174,-169,-137,7,9.52,3.62,.44)
def carefully(x,y,a,b,n,h=12.11,r=4.41,d=.52):
    row(x,y,a,b,n,h,r,d,True,.038)
carefully(-109,-31.8,-55,-31.8,11,13.81,4.68)
carefully(-66.5,-28,-66.5,-6.81,5,11.29,4.01)
carefully(-50.4,-33.8,-50.2,-9.59,5,10.84,4.37)
carefully(-112,-24.,-112,6.8,5,13.8,5.12)
carefully(-112.8,18.4,-112.5,65.,10,13.23,4.84)
carefully(-112,72.1,-68,71.5,8,13.58,5.17)
carefully(-116.7,93.,-116.7,187.,18,13.11,5.24)
carefully(-147,80,-208,80.,10,14.36,5.54)
carefully(-173,-42,-136,-42.48,7,13.1,4.34)
carefully(-128,10.4,-128,21.3,3,14.,5.1)
carefully(-129.7,60.7,-129.7,72.,3,12.74,4.03)
carefully(-170.4,87,-232,87,12,11.4,3.74)
carefully(-255.1,-89,-255.1,11.62,20,12.7,4.98)
carefully(-343.,-69,-343.,101.,30,12.68,4.37)
for a,b,c,d,n in [(-161,-51,-140,-34,11),(-145,3,-129,17,9),(-138,68,-119,76,5),(-215,67,-202,77,8),(-247,80,-222,106,12),(-293,-90,-194,-82,13)]:
    for j in range(n):tree(u(a,c),u(b,d),u(8.9,16.),u(3.15,5.45),True,.04)
# Fill the distant breaks between neighbouring groups of residential blocks.
for y in range(-416,391,56):
    tower(-676+u(-19,19),y,25,41,23,0,6.)
park(-700,-312,-580,241,314,18.63,7.5)
park(-555,-511,-255,-336,190,15.83,6.09)
park(-254,-286,-155,-192,55,9.7,3.85)
box(-366,-119,-.46,714,2.,.054,'909c84')
park(-667,-508,-407,-377,365,18.83,7.43)
park(-568,-377,-488,-70,216,17.2,6.52)
row(-446,-484,-446,-330,21,13.7,5.76,.6)
for j in range(8):
    box(-485.-j*39.,-331,-.49,22.,314.,.18,'717978')
    office(-509.-j*32.,-379.,23.91,42.,6,1)
for j in range(12):
    box(-591.,-415.+j*21.,0.,13.,15.,5.7,'8d756b')
    box(-591.,-415.+j*21.,5.71,14.1,15.91,.43,'767377')
trees=[p for p in trees if not (-146.<p[0]<-118.5 and -58.<p[2]<-25.)]
target=root/'film'/'data'/'district.json'
target.write_text(json.dumps([blocks,roofs,trees],separators=(',',':')),encoding='utf8')
print('Aerial set',len(blocks),len(roofs),len(trees),target.stat().st_size)
