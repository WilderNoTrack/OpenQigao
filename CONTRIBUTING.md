# 一起修正七高

## 只反馈也能参与

先搜索 [已有问题](https://github.com/WilderNoTrack/OpenQigao/issues)。没有相同记录时，选择[模型纠错](https://github.com/WilderNoTrack/OpenQigao/issues/new?template=model.yml)或[运行故障](https://github.com/WilderNoTrack/OpenQigao/issues/new?template=runtime.yml)。例如“80 号机位，面对舞东风时，记得入口在招牌右侧，2023 年在校，位置待核对”。回忆就有价值，不需要为了反馈重新拍摄。

注明依据属于亲历、实测、资料推断还是猜测。公开资料优先贴来源链接。请移除人脸、学生姓名、车牌、定位元数据和个人行程，不公开敏感设施信息。未经许可的照片、视频和字体文件请留在本地。

## 在 GitHub 网页改一个参数

1. 打开 [舞东风配置](campus/生活区/舞东风.yaml)，点击铅笔编辑，按 GitHub 提示创建自己的副本和分支。
2. 修改有依据的数字，保留字段名、英文冒号和空格。单位为米。面对店铺时，入口中心相对正立面中心向右为正。通行宽度须大于零且小于门框宽度。
3. 提交 Pull Request，写明机位、观察年份、理由和关联 Issue。一次修改一个主题。维护者会结合实景依据、同机位截图与路线检查审核。
4. 在 PR 的 Checks 里打开 Campus 运行记录，下载 `campus-review`。其中 `before` 和 `after` 分别是合并前及预期合并后的 01、78、80 号机位。其他机位请自行附图或请维护者协助。来自外部贡献者的工作流可能需维护者先批准运行。

## 在本地改建筑或漫游

Fork 后从最新 main 新建分支。按 [构建说明](README.md) 安装依赖。几何修改优先编辑 [建筑模块](七高校园模型/建模源文件/README.md) 和 YAML。全局原点在足球场中圈，单位米，X 向东、Y 向北、Z 向上，俯视逆时针为正。Godot 中 Y 向上，负 Z 向北。

```sh
python -m unittest discover -s tests -v
python build.py web
```

如需自动截图，可安装 Playwright。分别在修改前后构建，指定不同输出目录。每次使用同一套字体、机位和窗口尺寸。

```sh
python -m pip install playwright
python -m playwright install chromium
python tools/preview.py --views 12 56 --out 工作区/after
```

调整楼梯、入口或道路时，同步检查相邻墙面、门扇和 `courses.py` 的动线。涉及碰撞或 Godot 资源时按[实时漫游说明](七高实时漫游/制作工具/README.md)重建并运行双向检查。自动检查只覆盖采样位置，仍需目视检查遮挡和穿模。

不要提交缓存、完整场景二进制、导出包或第三方实拍。手工制作的独立构件请附导入代码、单位、原点和来源。不要加载他人提供的 pickle 文件，始终从本地源码生成。维护者合并前检查来源、测试、视觉差异及授权。提交代码适用 [MIT](LICENSE)，提交原创模型内容适用 [CC BY-NC 4.0](LICENSE-MODEL.md)。
