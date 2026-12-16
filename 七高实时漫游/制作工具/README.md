# 复建与维护

先在仓库根目录按[首页](../../README.md)安装依赖，另装 Godot 4.7 stable。编译纹理需要图形设备。将 Godot 加入 PATH 或将环境变量 GODOT 指向其可执行文件。

```sh
python -m pip install numba
python build.py godot
python tools/assemble.py
```

第一条构建命令重建模型、验证路线并生成数据，第二条编译地面、碰撞和鸟瞰场景，导入 UI 资源并双向检查路线。完成后在 Godot 中导入 `七高实时漫游/Godot工程/project.godot`，按 F5 运行。

## 目录关系

本目录与 Godot工程、Windows 同处于「七高实时漫游」。该文件夹、原模型的「七高校园模型」和「工作区」为同级目录。原始架构与修订模型由 七高校园模型/建模源文件/make.py 生成，路线取自同目录的 viewer/routes.json。输入只使用本项目生成的 工作区/build/campus.pkl，不要从不明来源加载 Python pickle 文件。

## 手动分步构建（可选）

以下步骤会覆盖相应的生成资源，建议先做副本。Windows 上使用过 Python 3.14、NumPy、Numba、SciPy、Blender 4.5.3 和 Godot 4.7 stable。制作源数据库所需的其他包见原模型的建模源文件/requirements.txt。

1. 按原模型的建模源文件/README.md 更新 campus.pkl 和路线数据。只改 Blender 文件不会同步到已生成的场景。
2. 先在 Godot工程 下建立 data 目录，然后在本目录按顺序运行 `python pack_scene.py`、`python aerial.py`、`python sky_access.py` 和 `python room_light.py`。分别生成场景与步行碰撞、鸟瞰网格、天空遮挡与程序纹理、室内光照。二进制中间文件位于 工作区/实时。
3. 在 PowerShell 里把 `$godot` 设为本机 Godot 4.7 可执行程序的完整路径，在本目录运行下列命令。生成 3D 纹理需要可用的图形设备。两个资源生成命令应使用有图形渲染的实例。

```powershell
$project = (Resolve-Path -LiteralPath '../Godot工程').Path
$raw = (Resolve-Path -LiteralPath '../../工作区/实时').Path
& $godot --path $project --script res://tools/assemble.gd -- $raw
& $godot --path $project --script res://tools/assemble.gd -- $raw aerial
& $godot --headless --path $project --import
& $godot --headless --path $project --script res://tools/check_walk.gd
```

4. 若要更新地图和缩略图，先保留 ui 下的原图。用 Godot 运行项目，分别附加 `-- --capture=输出目录 --atlas=输出目录 --size=2064x1720 --q=1` 和 `-- --capture=输出目录 --thumbs=输出目录 --size=880x540 --q=1`。将 map.png、previews.png 和 rooms.webp 放回 ui，重新导入资源。
5. 若要生成独立嵌入包，运行 `python embed.py`。将上面两个资源生成命令的路径改为 工作区/实时/hostDev，脚本改为 `res://compile.gd`，保留同一份输入和第二次的 aerial 参数。复制完整的 QigaoCampus 文件夹。这个步骤会将着色器、材质和场景依赖统一改到模块目录内。
6. 若要生成 Blender 轻量工程，先运行 `python lite.py`，再使用 Blender 4.5 的命令行参数 `--background --factory-startup --python-exit-code 1 -P lite.py -- --lite`。它会从原数据库选用较轻的植物模型，保留相机、灯光、分组和材质。

## 运行与检查

- 在 Godot 项目管理器导入 project.godot。按 F5 从加载画面进入。可直接打开 main.tscn 处理环境、相机与场景实例。
- 需要局部调整建筑时，先将 data/grounds.scn 保存副本，避免下次重新编译覆盖改动。近景、鸟瞰、天空遮挡和碰撞各自独立，只有改变的部分需要同步更新。
- 如需重新导出，在 Godot 4.7 的 Windows Desktop 预设中使用匹配的导出模板。运行版使用 Godot 官方 Windows x86_64 release 运行时和同名 PCK。
- 实时入口为 scripts/campus.gd，日照与画质在 scripts/daylight.gd，行走在 scripts/ground.gd，导览在 scripts/journey.gd，界面在 scripts/interface.gd。data/tour.json 包含机位、路线和灯位。
- 用 tools/check_walk.gd 正反向检查脚下地面和通行。测试覆盖指定路线，未遍历所有建筑部位。
- 若需重做移动测量，在可执行程序后使用 `--disable-vsync -- --capture=输出目录 --size=2560x1600 --bench=1,2,0 --frames=240`。先创建输出目录。测试给出交替画质的六组移动采样、每组帧时间与平均值，正常运行不使用这些选项。
