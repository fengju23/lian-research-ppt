# 理工科科研汇报 PPT · lian-research-ppt

把手绘草图、实验数据和装机渲染图整理成一份可讲解、可追溯的中文科研汇报。这套 Codex 技能源于一次托卡马克电磁学课程调研，适合需要同时讲清公式、装置结构与实验结论的课程展示、组会和答辩。

[在线预览 PDF](https://github.com/fengju23/lian-research-ppt/blob/main/examples/tokamak-fengju-2026-12-19.pdf) · [下载 PDF](https://github.com/fengju23/lian-research-ppt/raw/refs/heads/main/examples/tokamak-fengju-2026-12-19.pdf) · [下载可编辑 PPTX](https://github.com/fengju23/lian-research-ppt/releases/download/v1.0.0/tokamak-fengju-2026-12-19.pptx) · [下载技能 ZIP](https://github.com/fengju23/lian-research-ppt/releases/download/v1.0.0/lian-research-ppt-v1.0.0.zip) · [查看版本说明](https://github.com/fengju23/lian-research-ppt/releases/tag/v1.0.0) · [阅读技能指令](SKILL.md) · [MIT 许可](LICENSE)

![工作原理页示例，左侧由回旋运动引出粒子漂移，右侧说明磁场叠加、平衡和反馈](references/principle.png)

上图把回旋半径的推导收在左上角。左下接着说明磁力线闭合后为什么仍有粒子损失，右侧再解释磁场构型与控制办法。一个局部推导由此串起整页的物理问题。

## 完整案例 · 托卡马克磁约束聚变

**风举 · 2026 年 12 月 19 日 · 14 页**

[在线预览 PDF](https://github.com/fengju23/lian-research-ppt/blob/main/examples/tokamak-fengju-2026-12-19.pdf) · [下载 PDF（2.0 MiB）](https://github.com/fengju23/lian-research-ppt/raw/refs/heads/main/examples/tokamak-fengju-2026-12-19.pdf) · [下载可编辑 PPTX（29.3 MiB）](https://github.com/fengju23/lian-research-ppt/releases/download/v1.0.0/tokamak-fengju-2026-12-19.pptx)

在 GitHub 上即可逐页预览，无需安装技能。下载 PDF 后，可用章节书签跳转，点击正文上标或文献题名查阅来源。完整题录、图源和演讲备注请查看 PPTX。

| 页码 | 可以参考的做法 |
| --- | --- |
| 第 4 页 | 以研究目标、约束难题和装置剖面说明选题意义。 |
| 第 6 页 | 把单粒子回旋、磁场叠加和反馈控制放在一张图里，展示推导与物理图像的对应关系。 |
| 第 7、9 页 | 在 Blender 装机图上标出部件，用放电时序、能量去向和局部放大解释运行过程与工程难题。 |
| 第 11 页 | 按时间排列不同装置的实验结果，并单独标出在建进度与目标。 |
| 第 12、13 页 | 将 28 条参考文献对应到正文页码与具体结论，完整题录和图源见备注。 |

可分别编辑文字、箭头、页码和引文标注。部分公式与三维渲染为独立图片，可移动或替换。第三方照片及资料保留原署名，未纳入本技能的 MIT 许可。使用案例中的数据时，请按备注查阅原文并确认时效。

## 快速安装

1. 下载上方的 ZIP 并解压，找到直接包含 `SKILL.md` 的 `lian-research-ppt` 文件夹。
2. 把整个文件夹放进下表中的一个位置。若已有同名技能，先保留本地自定义版本，避免重复安装。
3. 在 Codex 中输入 `$lian-research-ppt` 试用。若列表未刷新，重启 Codex。路径说明见 [Codex 技能文档](https://developers.openai.com/codex/skills/)。

| 使用范围 | 安装完成后应能找到的文件 |
| --- | --- |
| Windows 当前用户 | `%USERPROFILE%\.agents\skills\lian-research-ppt\SKILL.md` |
| macOS / Linux 当前用户 | `~/.agents/skills/lian-research-ppt/SKILL.md` |
| 仅当前项目 | `<项目根目录>/.agents/skills/lian-research-ppt/SKILL.md` |

也可在项目根目录通过 Git 安装指定版本。

```sh
git clone --depth 1 --branch v1.0.0 https://github.com/fengju23/lian-research-ppt.git .agents/skills/lian-research-ppt
```

## 从一页开始

把草图、文献或装机图随请求附上。直接复制下面任一段，替换为自己的主题。

**推导与图解**

> 请用 $lian-research-ppt 做一页霍尔效应原理。左侧从洛伦兹力推导霍尔电压，右侧用样品剖面标出电流、磁场、载流子偏转和电压极性。只把关键结果标红。

**装置与工程难题**

> 请用 $lian-research-ppt 按我手绘的分区摆放这张 Blender 装机图。圈出散热和密封两个位置，在两侧分别放大。箭头要落到部件上。保留标题和已有颜色，先给我这一页的可编辑版本。

**修改旧稿与校对引文**

> 请用 $lian-research-ppt 对照所附论文核对这份 PPT。把引用上标放到具体数据后面，在文献页列出对应的幻灯片、原文图表和支持的结论。插入章首页后更新页码，其余排版不变。

## 版式预览

| 分层目录 | 章节封面 |
| --- | --- |
| ![四棱锥内部嵌图并指向章节](references/contents.png) | ![深蓝通栏和中宋标题](references/chapter.png) |
| **装置、流程和产物去向** | **按正文页码分组的文献** |
| ![托卡马克装置与放电过程](references/process.png) | ![文献查阅位置与对应结论](references/sources.png) |

共提供 8 种页型。上面的 5 张图是静态示例，图内的文献文字不能直接点击。另 3 种页型见[研究背景、工程局部放大与国际进展](references/layouts.md)。样例采用蓝白科研答辩风格，读者可按项目要求更换配色、章节数及字体。

## 可选的 PPTX 检查脚本

在技能目录下运行以下命令。脚本只需 Python 3.9 或更高版本及标准库，读取本地文件，不修改原稿，也不上传内容。

```sh
python -X utf8 scripts/check_pptx.py "我的汇报.pptx"
```

脚本按放映顺序列出每页的文字对象、图片、自动页码与链接项，提示疑似重复页。遵循[对象命名约定](references/checks.md)后，还能比对引用上标与文献编号，发现增删页后未更新的分组页码。

- 输出中的“复核”是提示。母版页码或刻意重复展示的页面可能触发提示。
- 脚本不负责生成幻灯片、验证论文真伪或检查视觉遮挡。生成可编辑 PPTX 需要当前环境支持演示文稿制作与导出。检查链接和放映效果时仍需打开原文及演示文件。
- 图例取自课程汇报，包含模型渲染与 AI 辅助绘制的示意图，仅用于展示版式。技能 ZIP、案例 PDF 和可编辑 PPTX 分开下载，ZIP 不含个人汇报原稿、模型源文件或第三方装置实拍照片。制作新报告时请核实数据、引用和素材使用范围。

## 许可

项目采用 [MIT License](LICENSE)。欢迎通过 [Issues](https://github.com/fengju23/lian-research-ppt/issues) 提交可以复现的排版或检查问题。提供示例时请先移除姓名、未公开数据和本机路径。
