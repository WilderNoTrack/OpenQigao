# 一起更新七高

**Issue 用来报告问题或讨论方案，Pull Request（PR）用来提交实际修改。** 一处有依据的修正可以直接提 PR。重建整栋楼、调整全校比例，或不同年份的资料互相矛盾时，建议先在 Issue 里商量。已有相关 Issue 就在原帖留言，避免重复劳动。

## 用 AI 修改模型

不熟悉 Python 也可以参与。你提供对校园的记忆和判断，AI 可以帮你定位代码、修改、运行检查和整理 PR。最后请亲自核对画面与改动。

1. [Fork OpenQigao](https://github.com/WilderNoTrack/OpenQigao/fork) 到自己的 GitHub 账号。用 GitHub Desktop 或 AI 编程工具克隆**自己的副本**，打开仓库根目录。已有副本时先同步上游 main。
2. 从最新 main 建一个分支，例如 `fix/wudongfeng-entrance`。把下方提示词里的括号内容换成你的观察。AI 无法直接看网页时，可以提供对应机位的模型截图。
3. 看修改前后的同一机位，检查附近的路、墙和门是否衔接。复核文件列表，只提交相关源码和配置。请把对比图放在 PR 描述里。
4. 将分支提交并推送到自己的 Fork，打开[上游仓库的比较页面](https://github.com/WilderNoTrack/OpenQigao/compare)，选择跨 Fork 比较。目标选 `WilderNoTrack/OpenQigao` 的 `main`，来源选自己 Fork 里的修改分支，然后点 **Create pull request**。
5. 在 PR 里写明依据、年份、机位和测试结果。有对应 Issue 时可写 `Closes #编号`。收到反馈后继续往同一分支推送，原 PR 会跟着更新。维护者合并后主分支生效，离线下载版随下一次发布更新。

### 可以复制给 AI 的提示词

```text
请先读仓库根目录的 AGENTS.md 和 CONTRIBUTING.md，再检查当前分支和未提交的改动。
我想修正【地点和机位】，观察年份为【年份】，差异和依据是【描述或公开链接】。
请先定位相关 YAML、Python 模块和受影响的路线，说明修改方案。
没有可靠尺寸时先列出不确定之处，不要把推测当实测。
只修改这一处的源文件，保留我已有的改动，不直接编辑导出的模型。
用相同的字体和机位保存修改前后截图，运行相关测试。
列出变更文件、实际通过和未运行的检查，起草中文 PR 标题和说明。
等我看完差异后再提交或推送。
```

以舞东风为例，[入口中心](campus/生活区/舞东风.yaml)会影响门洞和门前弯道。先看 **80 号机位**的门面，再用 **96 号机位**看石板路是否接上。自动预览只覆盖 01、78、80，96 号需要单独核对。如果本地缺少环境，在 PR 中说明，方便其他贡献者复核。

## 只反馈也能参与

先搜索 [已有问题](https://github.com/WilderNoTrack/OpenQigao/issues)。没有相同记录时，选择[模型纠错](https://github.com/WilderNoTrack/OpenQigao/issues/new?template=model.yml)或[运行故障](https://github.com/WilderNoTrack/OpenQigao/issues/new?template=runtime.yml)。例如“80 号机位，面对舞东风时，记得入口在招牌右侧，2023 年在校，位置待核对”。回忆就有价值，不需要为了反馈重新拍摄。

注明依据属于亲历、实测、资料推断还是猜测。公开资料优先贴来源链接。请移除人脸、学生姓名、车牌、定位元数据和个人行程，不公开敏感设施信息。未经许可的照片、视频和字体文件请留在本地。

## 在 GitHub 网页改一个参数

1. 打开 [舞东风配置](campus/生活区/舞东风.yaml)，点击铅笔编辑，按 GitHub 提示创建自己的副本和分支。
2. 修改有依据的数字，保留字段名、英文冒号和空格。单位为米。面对店铺时，入口中心相对正立面中心向右为正。通行宽度须大于零且小于门框宽度。
3. 提交 Pull Request，写明机位、观察年份和修改理由。有相关 Issue 时附上链接。一次修改一个主题。维护者会结合实景依据、同机位截图与路线检查审核。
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
python tools/preview.py --views 80 96 --out 工作区/before
# 修改 YAML 后重新构建，再截取相同视角
python build.py web
python tools/preview.py --views 80 96 --out 工作区/after
```

调整楼梯、入口或道路时，同步检查相邻墙面、门扇和 `courses.py` 的动线。涉及碰撞或 Godot 资源时按[实时漫游说明](七高实时漫游/制作工具/README.md)重建并运行双向检查。自动检查只覆盖采样位置，仍需目视检查遮挡和穿模。

不要提交缓存、完整场景二进制、导出包或第三方实拍。手工制作的独立构件请附导入代码、单位、原点和来源。不要加载他人提供的 pickle 文件，始终从本地源码生成。维护者合并前检查来源、测试、视觉差异及授权。提交代码适用 [MIT](LICENSE)，提交原创模型内容适用 [CC BY-NC 4.0](LICENSE-MODEL.md)。
