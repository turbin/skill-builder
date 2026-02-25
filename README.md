# Skill Builder

## 功能说明
Skill 规范文档 - skill-builder/SKILL.md

Skill 格式规范（YAML frontmatter）
SKILL.md 模板
自动创建流程
辅助脚本 - skill-builder/skill_builder.py

自动创建 Skill
列出所有 Skills
删除 Skill
支持 3 种模板

## 使用方法
方式1：直接对话

你直接对我说：

"帮我创建一个管理番茄钟的 skill"

我会帮你生成完整的 Skill。

方式2：命令行

### 创建新 Skill
python .claude/skills/skill_builder.py -c my-skill -d "描述" -t tool

### 列出所有 Skills
python .claude/skills/skill_builder.py -l

### 删除 Skill
python .claude/skills/skill_builder.py -r my-skill
支持的模板
模板	说明
tool	工具类 Skill
knowledge	知识类 Skill
automation	自动化类 Skill
现在你可以通过 /skill-builder 或直接描述需求来创建新 Skill！