"""Colour families and surface settings. Display colours use sRGB hex."""
from geometry import material
def fill(s):
 for line in s.splitlines():
  if line.strip():
   k,c,*opts=line.split()
   rough,metal,kind=(opts+['.65','0',''])[:3] if len(opts)==3 else (opts[0] if opts else '.65',opts[1] if len(opts)>1 else 0,'')
   material(k,c,float(rough),float(metal),kind)
fill("""
red B4553D .78 0 brick
red2 A34532 .8 0 brick
red3 C56548 .72 0 brick
deep 783529 .81 0 brick
redshade 763B30
redbrown 974231
tile 544F4D .63 0 roof
tile2 625957 .63 0 roof
tile3 383F42 .5 0 roof
ridge 585451
ridgeLite 827874
roofsteel 596C7B .39 .31 rib
rooflight C9D0D3 .46 .2 rib
paper F4EEDC
ivory E7E4D9 .69 0 stucco
pale D7D8D5
cc B9BBBA .77 0 cement
cc2 939898 .76 0 cement
cc3 73797E .7 0 cement
grano C2BCAF .72 0 stone
grano2 DED8CB .73 0 stone
grano3 88857F .7 0 stone
granodk 484748 .41 .1 stone
step C8C2B3 .57 0 cement
stepDark 9C998E .72 0 cement
stepLight E1DACC
shade 30373B
seal 462B24
vent 363E48 .41 .31
coping 414848 .51 .36
frame 27343B .32 .52
iron 202D33 .33 .6
ironLight 646F75 .36 .5
gold DBB368 .26 .67
gold2 F9DFA0 .32 .46
silver CCCECE .33 .57
chrom 9AA3A2 .29 .72
lite EBECE8 .43 .18
glass 3E596F .2 .36 glass
glass1 4F6A7F .2 .37 glass
glass2 35495B .26 .34 glass
glass3 638197 .2 .35 glass
reflect 4A728E .14 .55 curtain
reflect1 597F9C .16 .6 curtain
reflect2 83A0B1 .17 .56 curtain
skylight 89A4A7 .23 .3 skylight
ice 9FAFB4 .34 .2 glassbrick
ice2 B8C8C9 .38 .29 glassbrick
clear 7292A2 .18 .34 clear
darkglass 223D48 .22 .32 glass
drape A1B6C8 .73 0 fabric
drape2 758AA1 .73 0 fabric
walnut 523629 .58 0 wood
wood 90583B .58 0 wood
oak C18A55 .55 0 wood
maple DAB78C .57 0 wood
ash E6CEAB .57 0 wood
mahogany 542620 .54 0 wood
rafter 433632 .59 0 wood
charcoal 292A2A
fret 422B23
wht F9F6EB
chalk 235345
crimson A62122
flag E62A1F
schoolblue 2A5E97
navy 213A5B
teal 317973
sign B11F1B
brass CBA563 .33 .6
signblack 141914
scarlet CF3B30
yellow FBC644
violet 83538D
lamp FFE8B6 .45 0 lamp
striplight FFF7DE .45 0 lamp
road 54595C .89 0 asphalt
path 898985 .9 0 asphalt
pebble C7C8BA .86 0 cement
brickwalk A96250 .76 0 paver
plaza AC6051 .76 0 paver
plaza2 BB7059 .72 0 paver
pathstone B7AEA0 .78 0 stone
pathblue 949B9A .72 0 stone
ivorypath D3CBB9 .72 0 stone
plinth 384347
basalt 48515A
dirt 5B4535 .94 0 soil
bark 5F4939 .91 0 bark
bark2 746356 .83 0 bark
bark3 53463C .89 0 bark
bark4 9D9075 .89 0 bark
lawn 778E45 .94 0 turf
lawn2 658749 .94 0 turf
lawn3 8A9E4C .94 0 turf
moss 516A39 .94 0 turf
hedge 3F6B32 .92 0 bush
hedge2 647F32 .92 0 bush
hedge3 8F3C36 .92 0 bush
hedge4 2E583D .92 0 bush
lily 528141
leafdk 264431
rock 717468 .83 0 rock
rock2 938F82 .84 0 rock
rock3 555B55 .84 0 rock
water 315F5B .16 .38 water
pools 366466 .15 .3 water
wet 3A4244 .25 .24
pink D58593
pink2 E9A2AA
pink3 BF3152
pink4 A42335
flower FFD16F
violet2 A893DD
terracotta B75B42
track B3372C .81 0 rubber
lane EBD7BF
turf1 408222 .84 0 turf
turf2 88C63B .84 0 turf
turf3 618F40 .84 0 turf
court 2F7554 .8 0 rubber
court2 3F926D .8 0 rubber
court3 446F9C .79 0 rubber
court4 689FB6 .79 0 rubber
paintgreen 26966F .38 .32
rim E4532A
net D5D2CD
fence 263F37 .47 .32
board 9FC2BF .27 .28
blue 437C9F .47 .1
white FCFDF7
goldline F9CA62
sportsfloor CF9052 .53 0 parquet
rubberblue 35547E
velvet 9E2C36
seat 24677F
""")
# Palettes for individual leaf clusters. The first swatches are for underside leaves.
leafs=[
 '204732 305C39 47793F 608B44 80A758',
 '2C502A 497135 67923E 89A84A A2BF5D',
 '203E32 2C543D 356845 54834D 729C62',
 '425827 638335 86A43D A6BE45 B7CE67',
 '4E4624 907233 B38633 D99B3A E6B74A',
 '264039 315348 426E52 578158 759664',
 '4A282C 742C2F 993A3C BB4645 D55A46',
 '374C32 557040 759250 8FAF5B BECF7D']
for i,fam in enumerate(leafs):
 for j,col in enumerate(fam.split()):material('leaf%d%d'%(i,j),col,.77,0,'leaf')
