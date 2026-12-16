# 朝夕 · 摄影工程

这里保留三维摄影场景、横版和竖版镜头脚本。拍摄使用独立的 Godot 项目，不会重写实时漫游场景。本目录不包含实拍转场、原片、外部音源或成片。

完成 [Godot 资源编译](../七高实时漫游/制作工具/README.md) 后，在仓库根目录运行 `python tools/prepare_cinema.py`。脚本把几何、材质和机位复制到本目录并重建远景。水景布置读取 `film/data/pond.json`。

`story.py` 定义横版路径，`vertical.py` 定义竖版路径。拍摄脚本还需要 OpenCV、Godot 4.7 与 FFmpeg。可用环境变量 GODOT 和 FFMPEG 指向可执行文件。在准备资源后运行 `python cinema/render.py --help` 查看参数。拍摄过程会写入 `film/path.json`，请勿并行运行多个拍摄任务。
