# OpenQigao 协作约定

- 先读 README.md 和 CONTRIBUTING.md。从贡献者描述或已有 Issue 确认问题、依据和视角。小改动可直接提 PR，无需先开 Issue。对待确认的尺寸保留不确定性，不补造现场数据。
- 优先修改 campus 内 YAML 或七高校园模型/建模源文件内对应模块。新增可调参数要有校验和测试。避免顺带格式化无关模块。
- Python 场景单位米，足球场中圈为原点。X 东、Y 北、Z 上。使用现有坐标转换、材质与实例函数，保持随机种子稳定。
- 不直接修改生成的 GLB、BLEND、HTML、SCN 或路线 JSON。禁止提交本地影像、凭据、缓存、虚拟环境和个人路径。
- 运行 python -m unittest discover -s tests -v。几何变更运行 python build.py check，网页变更运行 python build.py web 并复核相关机位，碰撞变更执行 Godot 双向检查。
- 在 PR 中列出修改位置、实际测试结果、未验证项和同机位截图。遵守 LICENSE 与 LICENSE-MODEL.md。
