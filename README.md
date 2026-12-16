# OpenQigao · 七高三维校园

**[▶ 在 B 站看《朝夕 · 盛安街六六六号》](https://www.bilibili.com/video/BV1AammzCEGK/)** · [下载离线网页](https://github.com/WilderNoTrack/OpenQigao/releases/latest/download/OpenQigao.html) · [下载 GLB 模型](https://github.com/WilderNoTrack/OpenQigao/releases/latest/download/OpenQigao.glb) · [提交 Issue](https://github.com/WilderNoTrack/OpenQigao/issues/new/choose) · [用 AI 参与建模](CONTRIBUTING.md#用-ai-修改模型) · [Fork 项目](https://github.com/WilderNoTrack/OpenQigao/fork)

**你还记得从校门走到教室的那条路吗？** OpenQigao 用 Python 重建成都七中高新校区。你可以在 116 个机位和 26 条导览路线里寻找熟悉的角落，也可以和我们一起把它改得更像你记忆中的七高。

[![从校门沿树阵望向明德楼，点击前往 B 站观看《朝夕 · 盛安街六六六号》](docs/gallery/mingde.jpg)](https://www.bilibili.com/video/BV1AammzCEGK/)

## 三院连廊版 · v0.2.0

从 **103 号机位**看四楼露台，选 **第 17 条导览**从芙蓉书院走到墨池书院。二、三楼是有顶连廊，四楼为开放露台，五楼保留各院内部连桥。具体楼层和连接位置仍待校友核对。

| 想怎么逛 | 下载与使用 |
| --- | --- |
| 浏览器直接打开 | [离线网页](https://github.com/WilderNoTrack/OpenQigao/releases/download/v0.2.0/OpenQigao.html) · 无需安装，支持 WebGL 2 |
| 在校园里走动、查找房间 | [Windows x64 漫游](https://github.com/WilderNoTrack/OpenQigao/releases/download/v0.2.0/OpenQigao-Windows-x64.zip) · 完整解压，运行 EXE，按 M 看地图、U 查房间 |
| 查看或编辑模型 | [独立 GLB](https://github.com/WilderNoTrack/OpenQigao/releases/download/v0.2.0/OpenQigao.glb) · [Blender 精细版、流畅编辑版与 GLB](https://github.com/WilderNoTrack/OpenQigao/releases/download/v0.2.0/OpenQigao-Blender-GLB.zip) |
| 放进自己的 Godot 工程 | [Godot 4.7 嵌入包](https://github.com/WilderNoTrack/OpenQigao/releases/download/v0.2.0/OpenQigao-Godot.zip) · [接入说明](七高实时漫游/制作工具/嵌入模板/接入说明.md) |

模型布置了 195 间教室和 630 间寝室。数量、房号与陈设均为建模推定，不对应真实班级、床位或人员信息。[版本说明与校验值](https://github.com/WilderNoTrack/OpenQigao/releases/tag/v0.2.0)

## 一起把七高建得更像

**欢迎用 Codex、Claude Code 等 AI 工具直接修改模型，提交 Pull Request（PR）。小改动可以直接提 PR，无需先开 Issue。**

| 你想做什么 | 从这里开始 |
| --- | --- |
| 记得某处不一样，想告诉大家 | [提 Issue](https://github.com/WilderNoTrack/OpenQigao/issues/new?template=model.yml)，写下地点、差异和大致年份。只提供线索也很有用。 |
| 想自己动手，或让 AI 帮忙改 | [Fork 一份仓库](https://github.com/WilderNoTrack/OpenQigao/fork)，在自己的分支修改、预览，再[提交 PR](https://github.com/WilderNoTrack/OpenQigao/compare)。维护者审核合并后，大家就能在主分支拿到更新。 |
| 想接手别人发现的问题 | 浏览[已有 Issue](https://github.com/WilderNoTrack/OpenQigao/issues)，在下面留言认领，改好后在 PR 中关联它。 |

例如，想核对舞东风的入口，可以把下面这段话交给能读取仓库的 AI，补上自己的观察。

> 请先读 AGENTS.md 和 CONTRIBUTING.md，查看 80、96 号机位。我的观察是【填写年份、位置差异和依据】。先检查舞东风的 YAML 配置和门前弯道的关系。证据不足时请指出还需要确认什么，不要猜尺寸。修改后运行通行检查，给我看同机位前后对比，并起草 PR 说明。

[完整的 AI 协作步骤](CONTRIBUTING.md#用-ai-修改模型) · [不装开发工具，直接在网页改参数](CONTRIBUTING.md#在-github-网页改一个参数)

## 先逛一圈

下载 [OpenQigao.html](https://github.com/WilderNoTrack/OpenQigao/releases/latest/download/OpenQigao.html)，用启用 WebGL 2 的 Chrome 或 Edge 打开。浏览时无需联网。按左右键切换机位，拖动旋转，滚轮缩放。选择「漫游」用 WASD 移动，选择「沿路查看」体验已检查的动线。

发现差异时，点「反馈此处」打开 GitHub 表单。写清看到的差异和大致年份即可，也可以[直接提交 Issue](https://github.com/WilderNoTrack/OpenQigao/issues/new/choose)。请勿提交可识别个人的信息和未授权影像。

## 七高的一天

以下画面取自用本项目三维模型拍摄的短片[《朝夕 · 盛安街六六六号》](https://www.bilibili.com/video/BV1AammzCEGK/)。点击下方图片可查看 4K 原图。

| 芙蓉书院 · 走过中庭 | 墨池图书馆 · 沿书墙拾级而上 |
| :---: | :---: |
| [![晨光中的芙蓉书院中庭与连廊](docs/gallery/furong.jpg)](docs/gallery/furong.jpg) | [![墨池书墙、木阶和靠窗的书架](docs/gallery/library.jpg)](docs/gallery/library.jpg) |
| **操场 · 跑道转弯处** | **体育馆 · 篮球落地前** |
| [![足球场边的红色跑道与远处的教学楼](docs/gallery/track.jpg)](docs/gallery/track.jpg) | [![体育馆木地板上方弹起的篮球](docs/gallery/gym.jpg)](docs/gallery/gym.jpg) |
| **曦园 · 柳枝垂到水面** | **长廊 · 石桥旁的晚照** |
| [![从水面望向曦园的垂柳、睡莲和长廊](docs/gallery/pond.jpg)](docs/gallery/pond.jpg) | [![白色拱桥旁的花窗与亭檐](docs/gallery/bridge.jpg)](docs/gallery/bridge.jpg) |
| **西门 · 斜阳穿过树阵** | **明德楼 · 放学以后** |
| [![西门林荫路上被夕阳拉长的树影](docs/gallery/west.jpg)](docs/gallery/west.jpg) | [![暮色中的明德楼和渐暗的校园主路](docs/gallery/dusk.jpg)](docs/gallery/dusk.jpg) |

<details>
<summary>展开校园鸟瞰与更多建筑细节</summary>

![校园鸟瞰、明德楼、曦园水榭、书院、图书馆和体育馆的模型渲染](docs/campus.jpg)

</details>

## 从一处小修改开始

| 你想核对什么 | 查看机位 | 从哪里改 |
| --- | --- | --- |
| 三院连廊、露台和端厅 | 100–104、106–108 | [skywalks.py](七高校园模型/建模源文件/skywalks.py) |
| 教室课桌、黑板和门牌 | 105 | [roomkit.py](七高校园模型/建模源文件/roomkit.py) |
| 寝室、内廊和楼梯 | 109–116 | [bedrooms.py](七高校园模型/建模源文件/bedrooms.py) · [dormplan.py](七高校园模型/建模源文件/dormplan.py) |
| 舞东风的入口位置和弯道衔接 | 80、96 | [舞东风.yaml](campus/生活区/舞东风.yaml) |
| 红旗连锁的门面和店前路 | 78、94 | [红旗连锁.yaml](campus/生活区/红旗连锁.yaml) |
| 三座书院的台阶和平台 | 81–84 | [schoolstairs.py](七高校园模型/建模源文件/schoolstairs.py) |
| 图书馆水庭 | 12 | [library.py](七高校园模型/建模源文件/library.py) |
| 体育馆入口和西廊 | 69、73–75 | [gymnasium.py](七高校园模型/建模源文件/gymnasium.py) |

两家店所在楼段和部分门洞仍待确认。不同年份的回忆可能都准确，欢迎注明时间。模型尺寸来自影像估算，仅用于校园回忆和可视化。

## 从源码构建

安装 Python 3.13 或 3.14、Node.js 24 和 npm。以下命令在仓库根目录运行，推荐使用虚拟环境。Windows 默认读取本机中文字体。其他系统请先将环境变量 `CAMPUS_FONT` 设为可用的中文 TrueType 字体路径，例如 Linux 下的 `/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc`。不同字体会影响招牌字形。

```sh
git clone https://github.com/WilderNoTrack/OpenQigao.git
cd OpenQigao
python -m pip install -r requirements.txt
python build.py web
```

首次构建需联网安装依赖。生成的 [网页](七高校园模型/) 和 GLB 位于 `七高校园模型/`，重复构建会覆盖同名文件。无需下载摄影档案或安装 Blender。

| 命令 | 产物或检查 |
| --- | --- |
| `python -m unittest discover -s tests -v` | 快速检查 YAML 及其与建模代码的连接 |
| `python build.py check` | 生成几何并检查楼梯、导览、房间净空与两种精度下的室内穿插 |
| `python build.py model` | 完成上述检查并导出 GLB |
| `python build.py web` | 同时导出 GLB 和离线 HTML |
| `python build.py godot` | 生成 Godot 编译输入，需要额外安装 numba |

完整流程见 [建模与 Blender](七高校园模型/建模源文件/README.md)、[Godot 漫游](七高实时漫游/制作工具/README.md) 和 [影片镜头工程](cinema/README.md)。[贡献指南](CONTRIBUTING.md) 介绍机位对照和提交方法。

## 资料与授权

OpenQigao 由社区维护，与学校没有官方隶属关系。

[参考资料及估算范围](docs/references.md) · [代码 MIT](LICENSE) · [原创模型 CC BY-NC 4.0](LICENSE-MODEL.md)

原创校园模型、渲染图和网页内嵌的模型限署名、非商业使用。依赖库和第三方内容按各自许可处理。
