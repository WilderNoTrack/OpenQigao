"""Run with CPython, then Blender 4.5 in --background mode."""
from pathlib import Path
import sys, pickle
out=Path(__file__).resolve().parent.parent
work=out.parent/'工作区'/'实时'
source=out.parent/'七高校园模型'/'建模源文件'
work.mkdir(parents=True,exist_ok=True)
if '--lite' not in sys.argv:
    db=pickle.loads((work.parent/'build'/'campus.pkl').read_bytes())
    db['objects']=[(*o[:6],'all') for o in db['objects'] if o[-1]!='blender' or o[0].startswith('21 ')]
    keys={o[2] for o in db['objects']}
    db['meshes']={k:v for k,v in db['meshes'].items() if k in keys}
    (work/'lite.pkl').write_bytes(pickle.dumps(db,protocol=5))
    print(len(db['objects']),len(keys))
else:
    import bpy
    from mathutils import Vector
    sys.path.insert(0,str(source))
    import blender_scene as campus
    campus.build=work
    campus.args=['model','lite']
    campus.create()
    sc=bpy.context.scene
    sc.name='七高 · 流畅编辑'
    sc.frame_set(103)
    cam=sc.camera=next(m.camera for m in sc.timeline_markers if m.frame==103)
    # Keep the near shots in the default view, show the rest for final rendering.
    # This is a file-local view layer flag, the shared furniture meshes remain in the file.
    def simplify(layer):
        name=layer.name
        if name[-1:]=='F' and ' · ' in name:
            layer.hide_viewport=name not in ('芙蓉书院 · 1F','子云书院 · 3F','含章楼 · 1F','含章楼 · 2F','毓秀苑 · 2F')
        for child in layer.children:simplify(child)
    simplify(bpy.context.view_layer.layer_collection)
    for ob in bpy.data.objects:
        if ob.type in ('CAMERA','LIGHT'):
            ob.hide_set(True)
    for area in [a for s in bpy.data.screens for a in s.areas if a.type=='VIEW_3D']:
        space=area.spaces.active
        space.lock_camera=False
        space.clip_start=.065
        space.clip_end=1600
        sh=space.shading
        sh.type='SOLID';sh.light='STUDIO'
        sh.color_type='MATERIAL'
        sh.show_cavity=False;sh.show_shadows=False;sh.show_object_outline=False
        space.overlay.show_overlays=False
        space.lens=36.0
        r=space.region_3d
        r.view_perspective='PERSP'
        r.view_rotation=cam.rotation_euler.to_quaternion()
        r.view_distance=5.0
        r.view_location=cam.location+r.view_rotation@Vector((0,0,-5.0))
    notes=bpy.data.texts.get('阅读我｜机位目录')
    content=notes.as_string()
    notes.clear()
    notes.write('流畅编辑版    ·    独立副本\n\n在第 25 集合里打开某层的眼睛可显示该层家具。默认只显示五个示例楼层的陈设。所有楼层的家具仍可渲染。\n树木、灌丛和墙藤使用轻量网格。精细版保留逐叶植被。\n'
                '打开后是透视视图。鼠标放在 3D 区域，Shift + \x60 进入行走导航，WASD 移动，鼠标转向，滚轮调速，左键确认，Esc 取消。\n'
                '快捷键不对应时，按 F3 搜索“行走导航”或 Walk Navigation。\n'
                '机位与灯光的小图标默认隐藏，按时间轴机位或 F12 渲染仍然有效。需要直接调整时可在大纲视图重新显示。\n\n'+content)
    bpy.context.view_layer.update()
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(source.parent/'七高连廊_流畅编辑.blend'),compress=True)
