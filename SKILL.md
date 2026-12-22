---
name: lian-research-ppt
description: 制作或局部修改中文理工科科研汇报、课程调研与答辩 PPT。适用于托卡马克同款、国自然式蓝白高密度图解、四棱锥目录、原理推导、装配流程、工程局部放大、进展时间轴和带上标的可追溯引文。提供结构示意、成稿、实测版式和可编辑 PowerPoint 的制作指引。
---

# 理工科科研汇报 PPT

## 接到任务后直接执行

1. 识别这次要做的页型和交付物。用户要求先看一页时制作该页，要求整套时覆盖完整内容。沿用旧稿时先打开最新确认版，只动点名的对象。手绘决定分区，指定范例决定风格，标为「仅供内容参考」的 PPT 只提供待核实的知识点。
2. 全部路径以本文件所在目录为起点，无需原对话、原盘符或网页。**按下表直接查看对应的结构示意图和成稿 PNG**，读 [视觉规范](references/style.md) 及 [构图方法](references/composition.md) 中对应段落。指定“2.4 历史贡献”时，先看其版式示意，再看工作原理成稿。若无法查看图片，使用对应的分区与实测值，说明没有完成哪些视觉核对。
3. 写一句本页要证明的判断，在内部把每条关系分配到图、短标签、公式、箭头或出处。先用下面的命令取对应分区，按版心建立大区，在区内排小图，最后定位箭头、文字、上标和页码。图形承载推理。高密度来自一张图里能沿箭头读通多步关系。不要把一个局部公式放大成整页。
4. 需要画小图时读 [小图分镜及提示词](references/illustrations.md)。沿用图形时先看该页列出的真实图源。使用生图模型生成单个无字部件或同视角序列。保持整页文字、数字、图框和连接线独立，公式保留可编辑源。对照 [验收与交付](references/checks.md) 检查实际导出图，再交付。

## 选取与内容关系相符的页型

| 页型键 | 版式参考 | 成稿和迁移要点 |
| --- | --- | --- |
| cover / closing | [蓝带封面](references/diagrams/band.png) | [总封面](references/cover.png)和[结尾](references/closing.png)沿用中宋白字、横向蓝带与署名层级。 |
| contents | [四层结构](references/diagrams/contents.png) | [目录](references/contents.png)。小图放在四棱锥内部，沿右棱逐层引出章节。 |
| chapter | [通栏参考](references/diagrams/band.png) | [章首页](references/chapter.png)。章序上置，标题居中，两侧细线，章名与目录相同。 |
| background | [问题与解法](references/diagrams/background.png) | [背景](references/background.png)。目标、障碍、突破证据和右侧局部解法。 |
| principle | [2.4 历史贡献结构](references/diagrams/history.png)和[深蓝磁场原图](references/originals/fields.png) | [原理](references/principle.png)。左边推导、反例、后果，右边组合机制、平衡、反馈。 |
| process | [装置与时序](references/diagrams/system.png) | [流程](references/process.png)。上部连接设备、时序与信号，下部单独解释内在机理和去向。 |
| engineering | [部件与难题](references/diagrams/bottleneck.png)和[部件详图](references/originals/divertor.png) | [工程](references/engineering.png)。装配图居中，圈选对应局部，同侧放大，串起原因、失效和对策。 |
| progress | [发展历程](references/diagrams/stages.png) | [进展](references/progress.png)。上方实测按时间串联，下方分列在建项目与计划，标注截止日。 |
| sources / sources-more | 依据正文上标和最终页序排版 | [文献一](references/sources.png)和[文献二](references/sources-more.png)。一行说明一项来源、定位和支持的结论。 |

## AI 获取坐标与样式

使用 Python 3.9+ 标准库即可在技能根目录读取，其他目录下将脚本名换成绝对路径。将 principle 换成当前页型键。

```sh
python -X utf8 scripts/layout.py principle
python -X utf8 scripts/layout.py principle --all --json
python -X utf8 scripts/layout.py principle --ids 7 8 43 44 45 --json
python -X utf8 scripts/layout.py engineering --kind connector --json
```

仅指定页型时默认返回分区与图源。--json 只切换输出格式，取全部图层加 --all，取指定对象用 --ids 或 --kind。

没有 Python 时直接读 [geometry.json](references/geometry.json) 的 pages 下对应键。zones 给阅读顺序和作用，objects 按图层排列，box 是 1280 × 720 坐标系的左、上、宽、高，字号与线宽用 pt。图号和对象 ID 只用于取样。人可以用 [离线图谱](references/atlas.html) 点选查看同一组数据，AI 无需启动浏览器。

## 新主题如何复用

[电磁式扬声器单页案例](https://github.com/fengju23/lian-research-ppt/blob/main/examples/electromagnetic-speaker.png)将同一原理页迁移到动铁结构。左列用三幅波形推导倍频现象，右列先展示磁体、绕组和振膜，再分开描述静态平衡和小信号响应。该例无需闭环，改用分支。查看案例需要网络，离线制作只需包内示意、成稿与分区数据。

## 换题与约束

- 保留分区的任务和图文层级，换掉案例的人名、日期、名称、公式和数字。因果关系才画因果箭头，流向才画分叉，存在回传量才闭环。新对象结构不同就重定落点。没有可相加的物理量时取消加号，换成符合证据的比较或过程。
- 部件取用户模型，进展取可追溯的实物图。用户提供的手绘和第三方素材仅按其授权范围使用。不得把无关标志、个人信息或图内示例数据带进新页。
- 课堂稿和项目答辩的可读性优先。若文字溢出，先压短短语、拆解释到备注、重分配图框。局部太小就圈出来另放大。用户要求维持其他排版时锁定不涉及的对象。
- 交付可编辑 PPTX 的任务，应实际制作并核对文件。整页截图只用于比照。若当前环境只支持图像输出，明确说明可编辑性限制。