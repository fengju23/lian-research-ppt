# 理科科研汇报 PPT · lian-research-ppt

用 Codex 制作静态、可编辑的中文理科课程汇报、组会和答辩 PPT。围绕每页要回答的问题，组织推导、装置图和实验数据。多页任务可分给不同智能体制作，由主智能体逐页复审后合稿。

**[下载 v2.1.0 技能 ZIP](https://github.com/fengju23/lian-research-ppt/raw/refs/heads/main/dist/lian-research-ppt-v2.1.0.zip)** · [SHA-256 校验文件](https://github.com/fengju23/lian-research-ppt/raw/refs/heads/main/dist/lian-research-ppt-v2.1.0.zip.sha256) · [技能入口](SKILL.md) · [构图方法](references/composition.md) · [视觉规范](references/style.md)

| 案例 | 想看什么 | 直接获取 |
| --- | --- | --- |
| 电磁式扬声器 · 1 页 | 同一版式换到新课题，怎样从磁吸力讲到振膜发声 | [在线预览](examples/electromagnetic-speaker.png) · [可编辑 PPTX](https://github.com/fengju23/lian-research-ppt/raw/refs/heads/main/examples/electromagnetic-speaker.pptx) |
| 托卡马克磁约束聚变 · 14 页 | 从背景、原理、流程到工程难题与研究进展 | [在线预览 PDF](examples/tokamak-fengju-2026-12-19.pdf) · [可编辑 PPTX](https://github.com/fengju23/lian-research-ppt/releases/download/v1.0.0/tokamak-fengju-2026-12-19.pptx) |

## 新案例 · 电磁式扬声器的工作原理

![动铁式扬声器原理页，左侧用波形解释无偏置时的倍频，右侧用同一装置的三种状态说明永磁偏置和小信号响应](examples/electromagnetic-speaker.png)

[下载可编辑 PPTX](https://github.com/fengju23/lian-research-ppt/raw/refs/heads/main/examples/electromagnetic-speaker.pptx) · [下载高清 PNG，2560 × 1440](https://github.com/fengju23/lian-research-ppt/raw/refs/heads/main/examples/electromagnetic-speaker.png) · [查看实际配图提示词](examples/electromagnetic-speaker-prompt.txt)

这是一次跨主题试用。一个未继承原对话的助手拿到题目和技能包后，选择了固定线圈、铁质振膜的动铁式结构。左栏用三幅曲线回答“没有永磁偏置，为什么会出现倍频？”。右栏按永磁偏置、线圈通电和振膜受力排列，再分成静态平衡与小信号响应两部分。相比托卡马克的原理页，保留了双栏和分支，去掉了不适用的反馈环。

设备插图由生图模型一次生成四个视图，再分别裁入四个图片框。打开 PPTX 可编辑文字、公式中的字符、波形和箭头，替换图片。公式使用带上下标的文本。页面备注保留了近似条件和推导。公开副本清除了模板中的编辑者信息，未改动可见内容。

## v2.1.0 制作指南

| 任务 | 制作方法 |
| --- | --- |
| [多智能体分工与审核](references/collaboration.md) | 不同智能体分别交付可编辑单页和预览。主智能体按六项标准逐页复审，建议达到 90 分再合稿。科学错误、必留信息缺失、遮挡等问题直接退回。 |
| [几何图形与逻辑可视化](references/geometry.md) | 用小形状分割填字、汇聚条件、展开三维层次。加号可表示要素组合、共同作用或数值相加。 |
| [科研数据可视化](references/visualization.md) | 按关系选图，说明尺度和不确定度，复算误差与残差。附三种温度下的实验与理论对照排版。 |

新稿采用静态页面，核实科学数据及其适用条件，数字和英文字母用 Times New Roman，数值与单位留一个空格。两个历史案例按原样保留，制作新稿时只取适用的图解结构和版式。

## 版式资源

- **按问题选页型。** 可用封面、目录、章首页、研究背景、工作原理、工作流程、工程难题和进展展望，共 8 种。搭配 7 张[结构示意](references/diagrams)及[小图分镜](references/illustrations.md)查阅。
- **查找实测尺寸。** [版式数据](references/geometry.json)收录 39 个讲解分区、495 个可复用对象，保留原案例页码和图层编号。按 ID 读取时请使用图谱中实际存在的编号。
- **离线查看。** 解压整个安装包，打开 `references/atlas.html` 查看页面成稿、视觉架构和对象参数。成稿截图展示原案例，图层清单只列出供新稿取用的对象。请保留图片目录。
- **核对素材。** 公开版本使用重绘的结构示意，另附磁场改色前后样图、部件详图、提示词和裁剪参数。

| 参考结构 · 怎样组织论证 | 成稿 · 怎样落到物理问题 |
| --- | --- |
| ![原理页结构示意](references/diagrams/history.png) | ![托卡马克磁约束原理成稿](references/principle.png) |

## 安装和第一次调用

1. [下载 ZIP](https://github.com/fengju23/lian-research-ppt/raw/refs/heads/main/dist/lian-research-ppt-v2.1.0.zip) 并解压。找到直接包含 `SKILL.md` 的 `lian-research-ppt` 文件夹。技能包和案例 PPTX 分开下载。
2. 将整个文件夹放入以下任一位置。升级时先备份自定义修改，避免同时保留两份同名技能。不要只复制 `SKILL.md`。
3. 在 Codex 中输入 `$lian-research-ppt`，附上题目、资料和交付要求。若列表尚未更新，刷新技能列表。查看 [Codex 技能文档](https://developers.openai.com/codex/skills/)。

| 使用范围 | 安装后的入口 |
| --- | --- |
| Windows 当前用户 | `%USERPROFILE%\.agents\skills\lian-research-ppt\SKILL.md` |
| macOS / Linux 当前用户 | `~/.agents/skills/lian-research-ppt/SKILL.md` |
| 当前项目 | `<项目根目录>/.agents/skills/lian-research-ppt/SKILL.md` |

也可以在项目根目录克隆当前主分支，包含两个案例的仓库文件。

```sh
git clone --depth 1 https://github.com/fengju23/lian-research-ppt.git .agents/skills/lian-research-ppt
```

**试试换题**

> 请用 $lian-research-ppt 做一页电磁式扬声器的工作原理，先给我高清预览和可编辑的 PowerPoint 文件。

> 请用 $lian-research-ppt 对照我的 Blender 装配图解释工程难题。圈出散热和密封两个关键位置，在两侧分别放大，把原因、后果和对策连起来。

> 请用 $lian-research-ppt 将不同温度下的实测与理论曲线、残差和关键参数排成三列。再做一页说明实验条件如何共同作用。分别制作两页，由主智能体逐页审核。

并行协作、图像生成和 PowerPoint 排版需要运行环境提供相应工具。技能提供制作方法、参考素材和只读查询工具。不同模型可能采用不同的结构、取景和措辞。

## 完整案例 · 托卡马克磁约束聚变

**风举 · 2026 年 12 月 19 日 · 14 页**

[在线预览 PDF](https://github.com/fengju23/lian-research-ppt/blob/main/examples/tokamak-fengju-2026-12-19.pdf) · [下载 PDF（2.0 MiB）](https://github.com/fengju23/lian-research-ppt/raw/refs/heads/main/examples/tokamak-fengju-2026-12-19.pdf) · [下载可编辑 PPTX（29.3 MiB）](https://github.com/fengju23/lian-research-ppt/releases/download/v1.0.0/tokamak-fengju-2026-12-19.pptx)

在 GitHub 上即可逐页预览。下载 PDF 后可用章节书签跳转。图源和演讲备注见原始 PPTX。

| 页码 | 可以参考的做法 |
| --- | --- |
| 第 4 页 | 以研究目标、约束难题和装置剖面说明选题意义。 |
| 第 6 页 | 把单粒子回旋、磁场叠加和反馈控制放在一张图里，展示推导与物理图像的对应关系。 |
| 第 7、9 页 | 在 Blender 装机图上标出部件，用放电时序、能量去向和局部放大解释运行过程与工程难题。 |
| 第 11 页 | 按时间排列不同装置的实验结果，并单独标出在建进度与目标。 |

可分别编辑文字、箭头和页码。部分公式与三维渲染为独立图片，可移动或替换。第三方照片及资料保留原署名，未纳入本技能的 MIT 许可。使用案例中的数据时，请按备注查阅原文并确认时效。

## 查看版式和核对 PPTX

在技能根目录使用 Python 3.9 或更高版本，两个脚本仅依赖标准库。第一条查看讲解顺序和图源，第二条导出本页可复用图层参数，第三条检查本地 PPTX。

```sh
python -X utf8 scripts/layout.py principle
python -X utf8 scripts/layout.py principle --all --json
python -X utf8 scripts/check_pptx.py "我的汇报.pptx"
```

只想看单个对象时，可将 `--all` 换为 `--ids 7 8 43 44 45`。坐标单位为 1280 × 720 画布上的 px，字号与线宽为 pt。页型键和迁移建议见 [技能入口](SKILL.md)，其他排版例子见 [背景、工程与进展](references/layouts.md)。

[检查脚本](references/checks.md)按页统计文本、图片、图表、表格、自动页码和链接，标出时间轴和切换设置，提示可能缺图或重复的页面。仍需人工复核物理含义、图表精度和实际放映效果。

## 许可与反馈

技能代码与说明采用 [MIT 许可](LICENSE)。案例中的第三方照片、插图及资料按各自来源使用，未纳入该许可。建议公开案例前移除个人资料和本机路径。[反馈排版问题](https://github.com/fengju23/lian-research-ppt/issues) · [旧版 v1.0.0](https://github.com/fengju23/lian-research-ppt/releases/tag/v1.0.0)

