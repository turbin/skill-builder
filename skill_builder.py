#!/usr/bin/env python3
"""
自动创建 Claude Skill 的脚本
"""

import os
import sys
import argparse
from pathlib import Path

# 项目根目录 - skill-builder -> skills -> .claude -> project
SCRIPT_DIR = Path(__file__).parent  # skill-builder 目录
PROJECT_ROOT = SCRIPT_DIR.parent.parent.parent  # 项目根目录
SKILLS_DIR = PROJECT_ROOT / ".claude" / "skills"


def create_skill(name: str, description: str, content: str = None) -> Path:
    """创建新的 Skill"""
    skill_dir = SKILLS_DIR / name

    # 检查是否已存在
    if skill_dir.exists():
        print(f"❌ Skill '{name}' 已存在")
        return None

    # 创建目录
    skill_dir.mkdir(parents=True, exist_ok=True)

    # 默认内容
    if content is None:
        content = f"""---
name: {name}
description: {description}
---

# {name.replace('-', ' ').title()}

你是一个{name.replace('-', ' ')}助手。

## 你的能力

1. 能力1
2. 能力2

## 使用方法

```bash
command
```

## 示例

### 示例1
用户: "xxx"
你: 执行xxx
"""

    # 写入 SKILL.md
    skill_file = skill_dir / "SKILL.md"
    with open(skill_file, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"✅ Skill '{name}' 已创建: {skill_file}")
    return skill_dir


def list_skills():
    """列出所有 Skills"""
    print("\n📂 已安装的 Skills:")
    print("-" * 40)

    if not SKILLS_DIR.exists():
        print("❌ Skills 目录不存在")
        return

    for skill_dir in sorted(SKILLS_DIR.iterdir()):
        if skill_dir.is_dir():
            skill_file = skill_dir / "SKILL.md"
            if skill_file.exists():
                # 读取 description
                with open(skill_file, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    desc = ""
                    for line in lines:
                        if line.startswith("description:"):
                            desc = line.split(":", 1)[1].strip()
                            break

                print(f"  • {skill_dir.name}")
                if desc:
                    print(f"    {desc}")
            else:
                print(f"  • {skill_dir.name} (无 SKILL.md)")
    print()


def remove_skill(name: str):
    """删除 Skill"""
    skill_dir = SKILLS_DIR / name

    if not skill_dir.exists():
        print(f"❌ Skill '{name}' 不存在")
        return False

    import shutil
    shutil.rmtree(skill_dir)
    print(f"🗑️ Skill '{name}' 已删除")
    return True


def generate_skill_from_template(name: str, template: str, description: str = "", custom_args: dict = None) -> str:
    """从模板生成 Skill 内容"""
    title = name.replace("-", " ").title()

    templates = {
        "tool": f"""---
name: {name}
description: {description or f"Use when user wants to use {name}"}
---

# {title}

你是 {title} 助手。

## 你的能力

1. **功能1**: 描述
2. **功能2**: 描述
3. **功能3**: 描述

## 使用方法

### 命令行
```bash
python script.py --arg value
```

### 自然语言
直接告诉我要做什么

## 示例

### 示例1
用户: "帮我做xxx"
你: 执行xxx

## 注意事项

- 注意1
- 注意2
""",

        "knowledge": f"""---
name: {name}
description: {description or f"Use when user asks about {name}"}
---

# {title}

你是 {name.replace('-', ' ')} 领域的专家。

## 你的专业知识

### 主题1
详细说明...

### 主题2
详细说明...

## 使用方法

你可以直接问我关于 {name.replace('-', ' ')} 的问题。

## 示例

用户: "什么是xxx?"
你: 解释xxx...
""",

        "automation": f"""---
name: {name}
description: {description or f"Use when user wants to automate {name}"}
---

# {title}

你是自动化助手，帮助用户自动完成工作。

## 工作流程

### Step 1: 准备
描述...

### Step 2: 执行
描述...

### Step 3: 验证
描述...

## 使用方法

告诉我 "帮我xxx" 即可开始自动化流程。

## 示例

用户: "帮我xxx"
你:
1. 步骤1
2. 步骤2
3. 完成
"""
    }

    template_content = templates.get(template, templates["tool"])
    return template_content


def main():
    parser = argparse.ArgumentParser(description="Claude Skill 创建工具")
    parser.add_argument("--create", "-c", help="创建新 Skill")
    parser.add_argument("--description", "-d", help="Skill 描述")
    parser.add_argument("--template", "-t", choices=["tool", "knowledge", "automation"],
                        default="tool", help="使用模板")
    parser.add_argument("--list", "-l", action="store_true", help="列出所有 Skills")
    parser.add_argument("--remove", "-r", help="删除 Skill")
    parser.add_argument("--file", "-f", help="从文件创建 (SKILL.md 内容)")

    args = args = parser.parse_args()

    # 列出 Skills
    if args.list:
        list_skills()
        return

    # 删除 Skill
    if args.remove:
        remove_skill(args.remove)
        return

    # 创建 Skill
    if args.create:
        name = args.create

        # 检查名称有效性
        if not name.replace("-", "").replace("_", "").isalnum():
            print("❌ Skill 名称只能包含字母、数字、连字符和下划线")
            return

        description = args.description or f"Use when user wants to use {name}"

        # 从文件创建
        if args.file:
            with open(args.file, 'r', encoding='utf-8') as f:
                content = f.read()
            create_skill(name, description, content)
        else:
            # 使用模板
            content = generate_skill_from_template(name, args.template, description)
            create_skill(name, description, content)
        return

    # 显示帮助
    parser.print_help()
    print("\n📝 示例:")
    print("  # 创建新 Skill")
    print("  python skill_builder.py -c my-skill -d 'Use when user wants to...'")
    print("\n  # 使用模板创建")
    print("  python skill_builder.py -c my-tool -t tool -d 'Use when user wants to use my tool'")
    print("\n  # 列出所有 Skills")
    print("  python skill_builder.py -l")
    print("\n  # 删除 Skill")
    print("  python skill_builder.py -r my-skill")


if __name__ == "__main__":
    main()
