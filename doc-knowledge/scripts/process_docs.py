#!/usr/bin/env python3
"""
文档元数据处理脚本
- 扫描markdown文档
- 生成元数据
- 组织目录结构
- 生成检索索引
"""

import os
import json
import re
import shutil
from pathlib import Path
from datetime import datetime
from typing import Optional


def has_frontmatter(content: str) -> bool:
    """检查文档是否已有YAML frontmatter"""
    return content.strip().startswith('---')


def extract_existing_frontmatter(content: str) -> tuple[dict, str]:
    """提取现有的frontmatter"""
    if not has_frontmatter(content):
        return {}, content

    parts = content.split('---', 2)
    if len(parts) < 3:
        return {}, content

    frontmatter_str = parts[1].strip()
    body = parts[2].strip()

    # 简单解析YAML
    metadata = {}
    for line in frontmatter_str.split('\n'):
        if ':' in line:
            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip()
            # 处理列表格式 [a, b, c]
            if value.startswith('[') and value.endswith(']'):
                value = [v.strip() for v in value[1:-1].split(',')]
            metadata[key] = value

    return metadata, body


def create_frontmatter(name: str, description: str, keywords: list, category: str) -> str:
    """生成YAML frontmatter"""
    keywords_str = str(keywords).replace("'", '"')
    return f"""---
name: {name}
description: {description}
keywords: {keywords_str}
category: {category}
---

"""


def insert_frontmatter(content: str, frontmatter: str) -> str:
    """在文档头部插入frontmatter"""
    if has_frontmatter(content):
        _, body = extract_existing_frontmatter(content)
        return frontmatter + body
    return frontmatter + content


def normalize_category(category: str) -> str:
    """标准化分类名称"""
    # 移除特殊字符，统一命名
    category = category.strip()
    # 合并相似分类
    category_map = {
        '前端开发': '前端',
        'Web前端': '前端',
        '后端开发': '后端',
        '服务端': '后端',
        '系统设计': '系统架构',
        '架构设计': '系统架构',
    }
    return category_map.get(category, category)


def build_index(root_path: Path, documents: list[dict], categories: dict) -> dict:
    """构建检索索引"""
    category_list = []
    for cat_name, cat_info in categories.items():
        category_list.append({
            "name": cat_name,
            "description": cat_info.get("description", ""),
            "keywords": cat_info.get("keywords", []),
            "doc_count": cat_info.get("doc_count", 0),
            "path": f"{cat_name}/"
        })

    return {
        "version": "1.0",
        "generated_at": datetime.now().isoformat(),
        "root_path": str(root_path),
        "categories": category_list,
        "documents": documents
    }


def create_category_file(category_path: Path, name: str, description: str,
                         keywords: list, docs: list[dict]) -> None:
    """创建分类描述文件"""
    doc_list = "\n".join([
        f"- [[{d['name']}]] - {d['description'][:50]}..."
        for d in docs[:10]  # 最多显示10个
    ])

    content = f"""---
name: {name}
description: {description}
keywords: {keywords}
doc_count: {len(docs)}
---

## 目录概述

本目录包含 {len(docs)} 篇文档：

{doc_list}
"""
    (category_path / "_category.md").write_text(content, encoding='utf-8')


def main():
    import argparse
    parser = argparse.ArgumentParser(description='处理Markdown文档元数据')
    parser.add_argument('path', help='文档根目录路径')
    parser.add_argument('--dry-run', action='store_true', help='只预览不修改')
    parser.add_argument('--skip-existing', action='store_true', help='跳过已有元数据的文档')
    args = parser.parse_args()

    root = Path(args.path)
    if not root.exists():
        print(f"错误：目录不存在 {root}")
        return

    print(f"扫描目录: {root}")
    md_files = list(root.rglob("*.md"))
    print(f"找到 {len(md_files)} 个markdown文件")

    # 输出统计信息
    for f in md_files[:5]:
        print(f"  - {f.relative_to(root)}")
    if len(md_files) > 5:
        print(f"  ... 还有 {len(md_files) - 5} 个文件")


if __name__ == "__main__":
    main()
