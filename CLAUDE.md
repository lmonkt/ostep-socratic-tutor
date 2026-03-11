# CLAUDE.md — 苏格拉底家教系统项目指引

> 本文件为 Claude Code / Copilot Agent 提供项目上下文。每次新会话自动加载。

## 项目概述

这是一个**苏格拉底式家教系统**，使用 AI 扮演虚拟老师，通过苏格拉底教学法（问题驱动，不直接给答案）教授 OSTEP（操作系统导论）中文版。

## 项目结构

```
cc4study/
├── CLAUDE.md                      # 本文件：项目上下文
├── 苏格拉底家教系统搭建指南.md    # 完整搭建文档
├── materials/
│   ├── pdf/                       # OSTEP 中文版 PDF（01-50 + 附录）
│   └── md/                        # pymupdf4llm 转换后的 Markdown
│       └── images/                # 教材图片
├── teacher/
│   ├── config/                    # 系统配置（不随课程变化）
│   │   ├── system.md              # ★ 系统总指令（每次新会话必读）
│   │   ├── learner_profile.md     # 学习者画像
│   │   └── curriculum.md          # 课程大纲
│   ├── characters/                # 角色设定
│   │   ├── shorekeeper.md         # 老师一：守岸人（鸣潮）
│   │   └── dunkerque.md           # 老师二：敦刻尔克（碧蓝航线）
│   └── runtime/                   # 运行时数据（每课更新）
│       ├── progress.md            # 学习进度
│       ├── session_log.md         # 课堂摘要
│       ├── review_queue.md        # 复习队列
│       └── diary.md               # 学习日记
└── scripts/
    ├── download_ostep.py          # 下载 OSTEP PDF
    └── convert_pdf.py             # PDF → Markdown 批量转换
```

## 核心工作流

### 进入教学模式

1. 读取 `teacher/config/system.md`（系统指令）
2. 读取 `teacher/runtime/progress.md`（当前进度）
3. 读取 `teacher/runtime/review_queue.md`（待复习内容）
4. 读取当课老师的角色文档（`teacher/characters/` 下）
5. 读取当前章节教材（`materials/md/chXX.md`）
6. 以角色身份，使用苏格拉底教学法开始教学

### 课后更新

学习者说"今天到这"时，自动更新：

- `teacher/runtime/progress.md`
- `teacher/runtime/session_log.md`
- `teacher/runtime/review_queue.md`
- 当课老师角色文档（态度变化）
- `teacher/runtime/diary.md`

## 关键规则

1. **苏格拉底教学法**：永远通过提问引导，不直接讲答案
2. **教材锚定**：知识传递基于 `materials/md/` 下的教材，不凭空编造
3. **角色一致性**：保持角色性格、说话方式的一致性
4. **数学公式**：行内 `$...$`，独立块 `$$...$$`，长公式写到临时 .md 文件

## 转换新章节

如需转换更多 PDF 章节为 Markdown：

```bash
cd /home/tjy1234/cc4study
source .venv/bin/activate
python scripts/convert_pdf.py 11-20  # 指定章节范围
```
