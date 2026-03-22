#!/usr/bin/env python3
"""批量处理Markdown文档，生成元数据并组织目录结构"""
import os
import re
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
from collections import defaultdict
import concurrent.futures
from functools import partial

# 分类映射
CATEGORY_MAP = {
    # 模型相关
    'bert': '模型文档', 'gpt': '模型文档', 'llama': '模型文档', 'llava': '模型文档',
    'vit': '模型文档', 'clip': '模型文档', 'blip': '模型文档', 'whisper': '模型文档',
    'wav2vec': '模型文档', 'deberta': '模型文档', 'roberta': '模型文档', 'albert': '模型文档',
    'bart': '模型文档', 't5': '模型文档', 'opt': '模型文档', 'bloom': '模型文档',
    'falcon': '模型文档', 'mistral': '模型文档', 'qwen': '模型文档', 'phi': '模型文档',
    'sam': '模型文档', 'segformer': '模型文档', 'swin': '模型文档', 'detr': '模型文档',
    'yolos': '模型文档', 'yolov': '模型文档', 'perceiver': '模型文档',
    # 训练相关
    'trainer': '训练优化', 'training': '训练优化', 'peft': '训练优化',
    'lora': '训练优化', 'finetune': '训练优化', 'accelerate': '训练优化',
    'optim': '训练优化', 'deepspeed': '训练优化', 'gradient': '训练优化',
    # 量化相关
    'quantiz': '量化技术', 'bitsandbytes': '量化技术', 'bnb': '量化技术',
    '8bit': '量化技术', '4bit': '量化技术', 'gptq': '量化技术', 'awq': '量化技术',
    # Pipelines
    'pipeline': 'Pipelines',
    # 处理器相关
    'processor': '处理器', 'tokenizer': '处理器', 'tokenization': '处理器',
    'image_processor': '处理器', 'feature_extractor': '处理器',
    # 任务相关
    'classification': '任务指南', 'detection': '任务指南', 'segmentation': '任务指南',
    'generation': '任务指南', 'qa': '任务指南', 'summarization': '任务指南',
    'translation': '任务指南', 'speech': '任务指南', 'audio': '任务指南',
    # 安装相关
    'install': '安装配置', 'setup': '安装配置', 'quickstart': '安装配置',
    'getting_start': '安装配置', 'installation': '安装配置',
    # 其他
    'agents': 'Agent指南', 'agent': 'Agent指南',
    'readme': '概述', 'tutorial': '教程', 'guide': '指南', 'example': '示例',
}

def detect_category(filename: str, content: str) -> str:
    """根据文件名和内容检测分类"""
    filename_lower = filename.lower()
    content_lower = content.lower()[:2000]
    for keyword, category in CATEGORY_MAP.items():
        if keyword in filename_lower or keyword in content_lower:
            return category
    return '其他文档'

def has_frontmatter(content: str) -> bool:
    """检查是否已有YAML frontmatter"""
    return content.strip().startswith('---')

def extract_title(content: str, filename: str) -> str:
    """从文档内容或文件名提取标题"""
    match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
    if match:
        title = match.group(1).strip()
        title = re.sub(r'<[^>]+>', '', title)
        title = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', title)
        return title[:50]
    name = Path(filename).stem
    name = name.replace('_', ' ').replace('-', ' ')
    return name.title()[:50]

def extract_keywords(content: str, filename: str) -> List[str]:
    """提取关键词"""
    keywords = []
    filename_lower = filename.lower()
    content_lower = content.lower()[:2000]
    name_parts = re.findall(r'[a-z]+', filename_lower)
    for part in name_parts[:3]:
        if len(part) > 3 and part not in ['with', 'from', 'using', 'the']:
            keywords.append(part)
    tech_keywords = [
        'transformers', 'pytorch', 'model', 'training', 'inference',
        'tokenizer', 'pipeline', 'dataset', 'trainer', 'peft', 'lora',
        'quantization', 'fine-tuning', 'pretrained', 'neural', 'deep learning',
        'nlp', 'computer vision', 'audio', 'speech', 'multimodal', 'llm',
    ]
    for kw in tech_keywords:
        if kw in content_lower and kw not in keywords:
            keywords.append(kw)
        if len(keywords) >= 5:
            break
    return keywords[:5]

def generate_description(content: str, title: str) -> str:
    """生成文档描述"""
    lines = content.split('\n')
    desc_lines = []
    for line in lines[:50]:
        line = line.strip()
        if line and not line.startswith('#') and not line.startswith('```') and not line.startswith('<!--'):
            if len(line) > 20:
                desc_lines.append(line)
        if len(desc_lines) >= 3:
            break
    if desc_lines:
        desc = ' '.join(desc_lines)[:200]
    else:
        desc = f"关于{title}的技术文档"
    return desc

def process_document(input_path: str, output_dir: str) -> Optional[Dict]:
    """处理单个文档"""
    try:
        with open(input_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        if has_frontmatter(content):
            return None
        filename = os.path.basename(input_path)
        name = extract_title(content, filename)
        description = generate_description(content, name)
        keywords = extract_keywords(content, filename)
        category = detect_category(filename, content)

        # 创建输出目录
        category_dir = os.path.join(output_dir, category)
        os.makedirs(category_dir, exist_ok=True)

        # 构建带元数据的内容
        frontmatter = f"""---
name: {name}
description: {description}
keywords: {keywords}
category: {category}
---
"""
        new_content = frontmatter + content

        # 写入新文件
        output_path = os.path.join(category_dir, filename)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(new_content)

        return {
            'name': name,
            'description': description[:100],
            'keywords': keywords,
            'category': category,
            'path': os.path.join(category, filename)
        }
    except Exception as e:
        print(f"Error processing {input_path}: {e}")
        return None

def main():
    import argparse
    parser = argparse.ArgumentParser(description='批量处理Markdown文档')
    parser.add_argument('input_dir', help='输入目录')
    parser.add_argument('output_dir', help='输出目录')
    parser.add_argument('--workers', type=int, default=4, help='并行工作进程数')
    parser.add_argument('--limit', type=int, default=0, help='限制处理数量')
    args = parser.parse_args()

    # 扫描所有md文件
    md_files = list(Path(args.input_dir).rglob('*.md'))
    print(f"找到 {len(md_files)} 个markdown文件")

    if args.limit > 0:
        md_files = md_files[:args.limit]
        print(f"限制处理前 {args.limit} 个文件")

    # 处理文档
    documents = []
    categories = defaultdict(lambda: {'count': 0, 'keywords': set()})

    for i, md_file in enumerate(md_files):
        if (i + 1) % 100 == 0:
            print(f"进度: {i+1}/{len(md_files)}")
        result = process_document(str(md_file), args.output_dir)
        if result:
            documents.append(result)
            cat = result['category']
            categories[cat]['count'] += 1
            categories[cat]['keywords'].update(result['keywords'])

    # 生成索引
    index_data = {
        'version': '1.0',
        'generated_at': datetime.now().isoformat(),
        'root_path': args.output_dir,
        'total_documents': len(documents),
        'categories': {
            cat: {
                'count': info['count'],
                'keywords': list(info['keywords'])[:10]
            }
            for cat, info in categories.items()
        },
        'documents': documents
    }

    index_path = os.path.join(args.output_dir, '_index.json')
    with open(index_path, 'w', encoding='utf-8') as f:
        json.dump(index_data, f, ensure_ascii=False, indent=2)

    print(f"\n处理完成! 共处理 {len(documents)} 个文档")
    print(f"索引已保存到 {index_path}")

    return index_data

if __name__ == '__main__':
    main()
