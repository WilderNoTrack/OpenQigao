# 模型源文件

请先按[仓库首页](../../README.md)配置 Python 环境。网页与 GLB 由源码生成。

## 空间和结构

使用局部米制坐标。+X 向东、+Y 向北、+Z 向上，原点在足球场中圈。单体的局部正立面朝 −Y，角度以度数表示，从上方看逆时针为正。可在各模块的 mesh 或 at 语句中找到局部原点与旋转。重复构件用 put 进行实例化。

| 文件 | 控制内容 |
| --- | --- |
| make.py、geometry.py | 组装顺序、局部坐标、挤出、布尔轮廓、曲线、网格缓存和实例 |
| details.py、bays.py、palette.py | 文字轮廓、窗格、墙面、楼梯、栏板、屋顶和基本材质 |
| central.py、avenue.py | 明德楼、格致楼、天井、南门、主轴、长廊 |
| academy.py、interiors.py | 三大书院、普通教室、阶梯教室、钢琴厅和校史馆 |
| skywalks.py、walkdesign.py | 跨院连廊、四楼露台、端厅和导览采样线。楼层索引从 0 开始 |
| roomkit.py、plant_audit.py | 教室变体、房间索引与窗外树冠修整 |
| dormplan.py、bedrooms.py、dormpaths.py | 寝室布局与陈设、公共走廊、楼梯和动线 |
| schoolstairs.py、openings.py | 书院折返梯的闭合踏步剖面、平台、栏杆、门洞及开扇 |
| gymnasium.py | 体育馆两个外门、门厅、西廊、两道内门、球场和看台 |
| residences.py、shops.py、dining.py | 双苑前场、门厅、超市店面和店内陈设、知辛堂东面与中庭 |
| library.py、addition.py | 图书馆水庭、阅览区、书墙、门厅、室外器械和补充机位 |
| living.py、culture.py、sports.py | 生活区、国际部、博雅楼、田径场、场馆和室内 |
| garden.py、siteplan.py、flora.py、accents.py | 两处水景、云亭及木桥、街廓、庭院植物和树木 |
| blender_scene.py | 原生场景、程序化材质、灯光、相机、时间轴、渲染 |
| cameras.json | 8 台由航拍反求的参考相机，四元数按 w、x、y、z 排列 |
| doorcams.json | 4 个从地面视频反求的机位，按 85 至 88 帧排列 |
| verify_walk.py、courses.py | 检查踏步、平台、门槛与路线。通过后写出 viewer/routes.json |
| verify_rooms.py、verify_volume.py | 检查房间过道净空及精细和轻量几何中的穿插 |
| verify_saved.py | 在 Blender 重开主场景或导入 GLB 后，分别检查 26 条路线 |
| export.py | 标准 GLB 和离线查看器的数据。GLB 的根节点转换成 +Y 朝上 |
| viewer | Three.js 查看器源代码、反馈入口和单文件打包工具 |
| verify.py | 在 Blender 后台检查重开后的场景或重新导入的 GLB |

## 重新构建

以下命令在本目录执行。构建会重写同名导出物，中间数据位于仓库根目录的工作区/build。仅使用自己从可信代码生成的 campus.pkl。

```powershell
python -m pip install -r requirements.txt
python -X utf8 make.py
python -X utf8 verify_walk.py --all
python -X utf8 verify_rooms.py
python -X utf8 verify_volume.py
python -X utf8 verify_volume.py --lite
python -X utf8 export.py
```

Blender 后台使用其安装目录中的可执行文件。下方以已将 Blender 添加到 PATH 的环境为例。只读检查不会重存模型。

```powershell
blender -b --factory-startup --python-exit-code 2 -P blender_scene.py -- check save 七高连廊_精细.blend
blender -b --factory-startup "../七高连廊_精细.blend" --python-exit-code 2 -P verify.py
blender -b --factory-startup --python-exit-code 2 -P verify.py -- glb
blender -b --factory-startup "../七高连廊_精细.blend" --python-exit-code 2 -P verify_saved.py
blender -b --factory-startup --python-exit-code 2 -P verify_saved.py -- glb
```

单张渲染以第 56 号书墙为例。render 参数中的四项依次为帧、文件名、分辨率及采样数。用逗号连接多个请求，带 final 时写入上一级的“模型渲染”，省略 final 时写入中间目录。脚本尝试启用 OptiX，没有可用设备时使用 CPU。

```powershell
blender -b --factory-startup "../七高连廊_精细.blend" --python-exit-code 2 -P blender_scene.py -- load render 56:56_墨池书墙与阶梯:2400x1500:32 final
python -X utf8 viewer/build.py
```

网页使用 Three.js 和 esbuild，版本见 viewer/package-lock.json。参考资料见[来源说明](../../docs/references.md)。

## 可调整的关键尺寸

| 部位 | 位置或变量 | 同步复核 |
| --- | --- | --- |
| 宿舍门厅 | residences.py 的 YY、GY、GX、HZ、dormdoor 和 plaza | 窗列、平台、前场和门厅上沿，机位 22、54、76、85 至 88 |
| 两家超市 | residences.py 的 XWEST、XEAST、REDFACE、WUFACE、SHOPW，campus/生活区 下两份 YAML 中的入口中心、门框宽度和通行宽度 | 店面、门前步道、收银台、门洞和柜间距。两个地点按现有实拍与手绘图推测 |
| 体育馆 | gymnasium.py 的 X、Y、WEST、FOY、GDEP | 玻璃墙、平台台阶、奖杯墙、内门和侧廊，机位 69、73 至 75 |
| 三座书院 | academy.py 的 H 与 schoolstairs.py 的 LAND、N、Y0、RUN、GAP | 每个踏步的高度为 H ÷ (2 × N)，宽度为 RUN ÷ N。变动时同步核对 verify_walk.py 中独立设定的楼层高度和走廊采样线 |
| 知辛堂 | dining.py 的 easternface、diningatrium 以及 living.py 的 canteen | 中间门洞、外梯上平台、楼板开口和木饰面栏板 |
