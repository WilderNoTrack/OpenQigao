# OpenQigao · 七高三维校园

[下载离线网页](https://github.com/WilderNoTrack/OpenQigao/releases/latest/download/OpenQigao.html) · [下载 GLB 模型](https://github.com/WilderNoTrack/OpenQigao/releases/latest/download/OpenQigao.glb) · [报告建模问题](https://github.com/WilderNoTrack/OpenQigao/issues/new?template=model.yml) · [参与共建](CONTRIBUTING.md)

![校园鸟瞰、明德楼、曦园水榭、书院、图书馆和体育馆的模型渲染](docs/campus.jpg)

从南门到明德楼，或沿着弯曲的石板路走进舞东风。OpenQigao 用 Python 重建成都七中高新校区，提供 **99 个机位和 14 条导览路线**。欢迎学生、校友和建模爱好者一起核对校园细节。这是社区项目，与学校没有官方隶属关系。

## 先逛一圈

下载 [OpenQigao.html](https://github.com/WilderNoTrack/OpenQigao/releases/latest/download/OpenQigao.html)，用启用 WebGL 2 的 Chrome 或 Edge 打开。浏览时无需联网。按左右键切换机位，拖动旋转，滚轮缩放。选择「漫游」用 WASD 移动，选择「沿路查看」体验已检查的动线。

发现差异时，点「反馈此处」打开 GitHub 表单。写清看到的差异和大致年份即可，也可以[直接提交 Issue](https://github.com/WilderNoTrack/OpenQigao/issues/new/choose)。请勿提交可识别个人的信息和未授权影像。

## 从一处小修改开始

| 你想核对什么 | 查看机位 | 从哪里改 |
| --- | --- | --- |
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
| `python build.py check` | 生成几何并检查两种精度下的楼梯、门槛、净空和导览路线 |
| `python build.py model` | 完成上述检查并导出 GLB |
| `python build.py web` | 同时导出 GLB 和离线 HTML |
| `python build.py godot` | 生成 Godot 编译输入，需要额外安装 numba |

完整流程见 [建模与 Blender](七高校园模型/建模源文件/README.md)、[Godot 漫游](七高实时漫游/制作工具/README.md) 和 [影片镜头工程](cinema/README.md)。[贡献指南](CONTRIBUTING.md) 介绍机位对照和提交方法。

## 资料与授权

[参考资料及估算范围](docs/references.md) · [代码 MIT](LICENSE) · [原创模型 CC BY-NC 4.0](LICENSE-MODEL.md)

原创校园模型、渲染图和网页内嵌的模型限署名、非商业使用。依赖库和第三方内容按各自许可处理。
