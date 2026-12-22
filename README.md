# Blender Asset Rebuild Skill

**参考图不靠猜，交付不靠总分。** 适用于可编辑的 Blender 道具、角色、建筑和场景：先锁大形，再做分件、接缝和材质；逐关用证据验收。它不把单张照片当实测，也不要求安装 Blender MCP。

[快速开始](#快速开始) · [逐关验收](skills/blender-asset-rebuild/references/release-gates.md) · [变更日志](CHANGELOG.md) · [English overview](README.en.md)

## 快速开始

**Codex 安装**：在 Codex 中输入：

```text
$skill-installer install https://github.com/yang0w0/blender-asset-rebuild-skill/tree/main/skills/blender-asset-rebuild
```

也可把 `skills/blender-asset-rebuild/` 整个目录复制到项目的 `.agents/skills/`，或用户级的 `~/.agents/skills/`。找不到时再重启 Codex。其他支持 Agent Skills 目录格式的宿主请按各自文档安装；本仓库不是官方商城或插件。

**一个可以直接用的任务**：

> 使用 $blender-asset-rebuild 从三组原照重建这个道具。先冻结相机和大形，分离壳面、接缝和洞；保留未用于拟合的独立照片作复验。最终对正面、斜面和侧面逐张提交原图描边、同机位截图和叠图。任何必验项失败就不要发布。

## 整场搭建

[多区域场景搭建](skills/blender-asset-rebuild/references/large-scenes.md)包含分区、俯视布局、纵横剖面、曲面或变宽区域、重复单元和多机位复验。附带的 `review_layout.py` 可比较同坐标系的地标。

> 使用 $blender-asset-rebuild 根据现场图重建多区域场景。先给出分区粗模、关键截面和相邻区域平面，用不同方向和高度的机位核对遮挡。保留旧版和未确认的尺寸清单。

## 已有模型精修

从零建造与已有模型精修各有入口。精修锁定旧版、范围与机位，不重做无关区域；原图细化、局部与邻件比例、多角度叠图和逐关验收照常进行。每次修改都必须重新核对整体、分件及跨分件比例，并在复开最终版后实测。[比例回归关卡](skills/blender-asset-rebuild/references/proportion-regression.md)进入自动验收。见[现有模型精修流程](skills/blender-asset-rebuild/references/revision-workflow.md)。

## 从参考到交付

| 阶段 | 产物 |
| --- | --- |
| 找图与粗模 | 独立来源、适用角度、遮挡记录和大比例草模 |
| 分件、造型与表现 | 用同一方法处理硬壳、布绒和大型场景；分别核内部交界、真实留缝与接合 |
| 对照轮廓与材质 | 固定机位，用原图描线与同尺寸渲染叠合；分开核外轮廓、分色交界与材料 |
| 按关发布 | 每个适用项通过才发布，缺图或不一致就停在候选；验证可编辑、能复开和实际视口表现 |

### 本地试跑

Python 工具只读参考和掩膜，输出检查图及报告；无需 Blender、账户或联网。另有 Blender 内运行的模型和视口检查脚本，部分用法已在 Blender 5.2 LTS 复验；没有宣称覆盖所有版本或图形硬件。

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s skills/blender-asset-rebuild/scripts -p 'test_review*.py' -v
python examples/synthetic_seam.py --out demo-output
```

例子生成两个虚构部件的同机位边界和报告，不含实际项目或上传的照片。使用哪张图、遮挡哪里、像素容限与实物尺寸仍需有证据。脚本不会替你自动对齐、判材质或把验收记录当真相。

## 维护方式

本仓库是主维护源。安装目录使用一个通用 Skill，不按物体类型拆成多个；`references/` 按需阅读，验收脚本只在需要时运行。原演唱会项目保留可直接使用的副本，通过版本和提交号对应。本仓库迁移了公开项目中的 Skill 提交；未迁移演唱会 .blend、照片、成片或工作日志。项目中既有的已发布资产仍留在[原项目发行页](https://github.com/yang0w0/tomorrow-world-blender/releases)。

欢迎用 Issues 报告可复现的问题。提交示例时请用自制几何或明确获准公开的素材。结构参考 [Agent Skills 规范](https://agentskills.io/specification)、[OpenAI Skills](https://github.com/openai/skills)、[Anthropic Skills](https://github.com/anthropics/skills) 和 [Blender Skills](https://github.com/arjun988/blender-skills)。[原始内容与依赖的授权说明](LICENSE.md)分别列明，不借用上游授权替本仓库新内容授权。
