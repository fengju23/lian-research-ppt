---
name: lian-research-ppt
description: 制作、续做和局部修改中文理科科研汇报、课程调研与开题答辩的静态可编辑 PPT。适用于多智能体分页面制作与复审、蓝白高密度图解、几何构图、立体剖面、原理推导、科研数据可视化、误差与多面板图、装置流程和进展时间轴。
---

# 理科科研汇报 PPT

## 先确定范围和分工

1. 读取最新确认稿和用户指定的材料。手绘决定分区，指定范例决定风格，只供内容参考的材料用来核实知识点。只做用户点名的页或对象。要样稿就先交该页及预览，要整套就覆盖全部指定内容。
2. 多页任务先读[多智能体分工与审核](references/collaboration.md)。主智能体定页序、版心、字体、配色和必留信息。优先让不同子智能体各自独立完成一页，主智能体逐页看渲染图、核对数据、退回返工并复审，最后统一合稿。单页用相同标准自检。
3. 每页先写清要回答的科学问题和一句判断。指出支撑判断的观测、条件或推导。先定大区和阅读方向，再排小图、短语、公式、连接符和页码。新稿以最后一项实质内容收束。只做静态展示，不添加动画、自动播放或切换特效。

## 根据任务读取对应指南

| 制作任务 | 具体操作 |
| --- | --- |
| 复现版式 | 查下表对应的结构示意和成稿，结合[视觉规范](references/style.md)与[构图方法](references/composition.md)确定版心。指定“2.4 历史贡献”时先看原型结构，再看原理成稿。 |
| 表达逻辑 | 读[几何图形与逻辑可视化](references/geometry.md)。将短语嵌入分割圆、分层立体图或矩阵，用对齐、分支和汇聚说明关系。**加号可表示要素组合、共同作用或数量相加**。用带动词的箭头说明推进、推导或因果。 |
| 绘制数据 | 读[科研数据可视化](references/visualization.md)。按科学问题选图。区分实测、模拟和目标，写明单位、样本量与误差含义，抽样复算。数据图用真实数据绘制，保留可编辑图表或底表。 |
| 绘制小图 | 读[小图分镜及提示词](references/illustrations.md)。先查看原始部件和方向，需要原创示意时单独生成无字部件或同视角序列。用可编辑对象叠加标签、箭头和公式。 |
| 导出与返工 | 逐页按[验收与交付](references/checks.md)核对实际文件。建议达到 90 分再合稿，科学错误、必留内容缺失、遮挡等问题优先返工。 |

## 选取与内容关系相符的页型

| 页型键 | 版式参考 | 成稿和迁移要点 |
| --- | --- | --- |
| cover | [蓝带封面](references/diagrams/band.png) | [总封面](references/cover.png)。中宋白字、横向蓝带，标题居中，署名层级清楚。 |
| contents | [四层结构](references/diagrams/contents.png) | [目录](references/contents.png)。小图放在四棱锥内部，沿右棱逐层引出章节。 |
| chapter | [通栏参考](references/diagrams/band.png) | [章首页](references/chapter.png)。章序上置，标题居中，两侧细线，章名与目录相同。 |
| background | [问题与解法](references/diagrams/background.png) | [背景](references/background.png)。目标、障碍、突破证据和右侧局部解法。 |
| principle | [2.4 历史贡献结构](references/diagrams/history.png)和[深蓝磁场原图](references/originals/fields.png) | [原理](references/principle.png)。左边推导、反例、后果，右边组合机制、平衡、反馈。 |
| process | [装置与时序](references/diagrams/system.png) | [流程](references/process.png)。上部连接设备、时序与信号，下部单独解释内在机理和去向。 |
| engineering | [部件与难题](references/diagrams/bottleneck.png)和[部件详图](references/originals/divertor.png) | [工程](references/engineering.png)。装配图居中，圈选对应局部，同侧放大，串起原因、失效和对策。 |
| progress | [发展历程](references/diagrams/stages.png) | [进展](references/progress.png)。上方实测按时间串联，下方分列在建项目与计划，标注截止日。 |

## 查阅实测坐标与样式

使用 Python 3.9+ 标准库即可在技能根目录读取，其他目录下将脚本名换成绝对路径。将 principle 换成当前页型键。

```sh
python -X utf8 scripts/layout.py principle
python -X utf8 scripts/layout.py principle --all --json
python -X utf8 scripts/layout.py principle --ids 7 8 43 44 45 --json
python -X utf8 scripts/layout.py engineering --kind connector --json
```

仅指定页型时默认返回分区与图源。--json 只切换输出格式，取全部可复用图层加 --all，取指定对象用 --ids 或 --kind。

没有 Python 时直接读 [geometry.json](references/geometry.json) 的 pages 下对应键。zones 给阅读顺序和作用，objects 按原稿图层顺序排列，原有 ID 可能不连续，box 是 1280 × 720 坐标系的左、上、宽、高，字号与线宽用 pt。图号和对象 ID 只用于取样。人可以用 [离线图谱](references/atlas.html) 点选查看同一组数据，AI 无需启动浏览器。

## 新主题如何复用

[电磁式扬声器单页案例](https://github.com/fengju23/lian-research-ppt/blob/main/examples/electromagnetic-speaker.png)将同一原理页迁移到动铁结构。左列用三幅波形推导倍频现象，右列先展示磁体、绕组和振膜，再分开描述静态平衡和小信号响应。该例无需闭环，改用分支。查看案例需要网络，离线制作只需包内示意、成稿与分区数据。

## 换题与约束

- 保留分区的任务和图文层级，用新课题的变量、条件与证据重建图解。多个因素协同时可写“气象条件 ＋ 贮藏特性 ＋ 库容要求”，再引向“确定设计参数”。写数学等式时核对量纲和定义。反馈环须能指出回传量。
- 中文正文用微软雅黑，章首页用华文中宋。数字与英文字母用 Times New Roman，数值与单位留一个空格，如 2000 吨、25 °C、10 μm。变量斜体，单位正体。沿用旧稿时不更动锁定对象。
- 部件取用户模型，进展取可追溯的实物图。用户提供的手绘和第三方素材仅按其授权范围使用。不得把无关标志、个人信息或图内示例数据带进新页。
- 课堂稿和项目答辩的可读性优先。若文字溢出，先压短短语、拆解释到备注、重分配图框。局部太小就圈出来另放大。用户要求维持其他排版时锁定不涉及的对象。
- 交付可编辑 PPTX 的任务，应实际制作并核对文件。不能查看图片时使用实测分区，说明尚未完成的视觉检查。整页截图只用于比照。若当前环境只支持图像输出，明确说明可编辑性限制。
