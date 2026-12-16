"""Create an isolated blank host project and namespace every dependency of the additive campus."""
from pathlib import Path
import shutil,re,json
out=Path(__file__).resolve().parent.parent
proj=out/'Godot工程'
host=out.parent/'工作区'/'实时'/'hostDev'
site=host/'QigaoCampus'
for p in (host,site,site/'data',site/'shaders'):p.mkdir(exist_ok=True,parents=True)
def put(path,s):
    path.write_text(s,encoding='utf-8')
def namespace(file):
    return file.read_text(encoding='utf-8').replace('res://shaders/','res://QigaoCampus/shaders/').replace('res://data/','res://QigaoCampus/data/')
for path in (out/'制作工具'/'嵌入模板').iterdir():
    if path.is_file():shutil.copy2(path,site/path.name)
for path in (proj/'shaders').iterdir():
    if path.suffix not in ('.gdshader','.gdshaderinc'):continue
    s=namespace(path)
    if path.name=='materials.gdshaderinc':
        s=s.replace('uniform sampler3D sky_grid','uniform mat4 world_to_campus = mat4(1.0);\nuniform sampler3D sky_grid')
        s=s.replace('world_pos = (MODEL_MATRIX*','world_pos = (world_to_campus*MODEL_MATRIX*')
        s=s.replace('vec3 vol=(world_pos+nw*.66','vec3 vol=(world_pos+normalize(mat3(world_to_campus)*nw)*.66')
    put(site/'shaders'/path.name,s)
tour=json.loads((proj/'data'/'tour.json').read_text(encoding='utf-8'))
put(site/'data'/'locations.gd','extends RefCounted\nconst SITE:Dictionary='+json.dumps(tour,ensure_ascii=False,separators=(',',':'))+'\n')
rooms = json.loads((proj/'data'/'rooms.json').read_text(encoding='utf-8'))
put(site/'data'/'room_index.gd','extends RefCounted\nconst ROOMS:Array='+json.dumps(rooms,ensure_ascii=False,separators=(',',':'))+'\n')
put(site/'occluders.gd',namespace(proj/'scripts'/'occluders.gd'))
logic=namespace(proj/'scripts'/'rooms.gd').replace('res://scripts/occluders.gd','res://QigaoCampus/occluders.gd')
source='JSON.parse_string(FileAccess.get_file_as_string("res://QigaoCampus/data/rooms.json"))'
assert source in logic
logic=logic.replace(source,'preload("res://QigaoCampus/data/room_index.gd").ROOMS.duplicate(true)')
put(site/'rooms.gd',logic)
main=namespace(proj/'main.tscn')
light='[gd_scene format=3]\n\n'+'\n'.join(l for l in main.splitlines() if l.startswith('[ext_resource') and ('3_sky' in l or '4_cloud' in l))
light+='\n\n'+main[main.index('[sub_resource'):main.index('[node name="Campus"')]
light+='[node name="Daylight" type="Node3D"]\n\n'+main[main.index('[node name="World"'):main.index('[node name="Grounds"')]+main[main.index('[node name="Base"'):main.index('[node name="Eyes"')]
light=light.replace('[gd_scene format=3]','[gd_scene format=3]\n\n[ext_resource type="Script" path="res://QigaoCampus/Daylight.gd" id="day_script"]').replace('[node name="Daylight" type="Node3D"]','[node name="Daylight" type="Node3D"]\nscript = ExtResource("day_script")')
put(site/'Daylight.tscn',light)
put(host/'compile.gd',namespace(proj/'tools'/'assemble.gd'))
put(host/'project.godot','config_version=5\n[application]\nconfig/name="七高 · 空白工程集成测试"\nrun/main_scene="res://QigaoCampus/Preview.tscn"\nconfig/features=PackedStringArray("4.7","Forward Plus")\n[physics]\n3d/physics_engine="Jolt Physics"\n[rendering]\nrenderer/rendering_method="forward_plus"\nanti_aliasing/quality/msaa_3d=1\nlights_and_shadows/directional_shadow/size=4096\n')
print(host)
