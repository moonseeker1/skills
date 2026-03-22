#!/usr/bin/env python3
"""
动态分类管理器
- 自动分析文档内容并创建/更新分类
- 支持分类合并和细分
- 跟踪分类演进历史
"""

import os
import json
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple, Optional
from collections import defaultdict
import difflib


class DynamicCategoryManager:
    """动态分类管理器"""

    def __init__(self, index_path: str):
        self.index_path = Path(index_path)
        self.index_data = self._load_index()
        self.evolution_history = self._load_evolution_history()

    def _load_index(self) -> dict:
        """加载索引文件"""
        if self.index_path.exists():
            with open(self.index_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            'version': '2.0',  # 升级版本号以支持动态分类
            'generated_at': datetime.now().isoformat(),
            'root_path': str(self.index_path.parent),
            'categories': {},
            'documents': [],
            'category_keywords': {}  # 新增：动态关键词映射
        }

    def _load_evolution_history(self) -> dict:
        """加载分类演进历史"""
        history_path = self.index_path.parent / '_category_evolution.json'
        if history_path.exists():
            with open(history_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            'version': '1.0',
            'history': []
        }

    def _save_evolution_history(self):
        """保存分类演进历史"""
        history_path = self.index_path.parent / '_category_evolution.json'
        with open(history_path, 'w', encoding='utf-8') as f:
            json.dump(self.evolution_history, f, ensure_ascii=False, indent=2)

    def analyze_document(self, doc_content: str, doc_name: str) -> Dict:
        """分析文档内容，返回分类建议"""
        # 提取关键信息
        keywords = self._extract_keywords(doc_content)
        themes = self._extract_themes(doc_content)
        suggested_category = self._suggest_category(keywords, themes, doc_content)

        return {
            'keywords': keywords,
            'themes': themes,
            'suggested_category': suggested_category,
            'confidence': self._calculate_confidence(keywords, themes, suggested_category)
        }

    def _extract_keywords(self, content: str) -> List[str]:
        """提取关键词"""
        # AI相关关键词
        ai_keywords = {
            # 模型类型
            'gpt', 'llama', 'bert', 'vit', 'clip', 'whisper', 'blip', 'sam',
            'mistral', 'qwen', 'phi', 'falcon', 'bloom', 'opt',
            # 技术领域
            'lora', 'peft', 'qlora', 'adalora', 'finetune', '微调',
            'quantiz', '量化', '8bit', '4bit', 'gptq', 'awq',
            'inference', '推理', 'deploy', '部署',
            # 框架工具
            'pytorch', 'tensorflow', 'jax', 'transformers',
            'accelerate', 'deepspeed', 'wandb',
            # 任务类型
            'nlp', 'cv', 'classification', 'detection', 'segmentation',
            'qa', 'summarization', 'translation', 'generation'
        }

        content_lower = content.lower()
        found_keywords = []

        for keyword in ai_keywords:
            if keyword in content_lower:
                found_keywords.append(keyword)

        return list(set(found_keywords))[:10]  # 最多返回10个关键词

    def _extract_themes(self, content: str) -> List[str]:
        """提取主题"""
        themes = []

        # 主题检测规则
        theme_patterns = {
            '模型架构': r'(模型|model|architecture|transformer|attention)',
            '训练优化': r'(训练|training|优化|optim|学习|learning)',
            '微调技术': r'(微调|finetune|peft|lora|适配|adapt)',
            '量化压缩': r'(量化|quantiz|压缩|compress|bit)',
            '推理部署': r'(推理|inference|部署|deploy|服务|serving)',
            '框架工具': r'(框架|framework|工具|tool|库|library)',
            '应用任务': r'(应用|application|任务|task|场景|scenario)',
        }

        for theme, pattern in theme_patterns.items():
            if re.search(pattern, content, re.IGNORECASE):
                themes.append(theme)

        return themes

    def _suggest_category(self, keywords: List[str], themes: List[str], content: str) -> str:
        """建议分类"""
        # 1. 先尝试匹配现有分类
        existing_categories = list(self.index_data.get('categories', {}).keys())

        if existing_categories:
            # 计算与现有分类的相似度
            similarities = []
            for category in existing_categories:
                similarity = self._calculate_category_similarity(
                    category, keywords, themes, content
                )
                similarities.append((category, similarity))

            # 找到最相似的分类
            best_match = max(similarities, key=lambda x: x[1])
            if best_match[1] > 0.7:  # 相似度阈值
                return best_match[0]

        # 2. 基于主题创建新分类
        if themes:
            # 选择最相关的主题作为分类名
            primary_theme = themes[0]
            return self._refine_category_name(primary_theme, keywords)

        # 3. 默认分类
        return '其他文档'

    def _calculate_category_similarity(self, category: str, keywords: List[str],
                                       themes: List[str], content: str) -> float:
        """计算与现有分类的相似度"""
        # 获取分类的关键词
        category_keywords = self.index_data.get('category_keywords', {}).get(category, [])

        if not category_keywords:
            # 如果分类没有关键词，使用分类名本身
            category_keywords = [category.lower()]

        # 计算关键词重叠度
        keyword_overlap = len(set(keywords) & set(category_keywords)) / max(len(keywords), 1)

        # 计算主题相关性
        theme_match = 1.0 if category in themes else 0.0

        # 内容相似度（简单版本：检查分类名是否在内容中）
        content_match = 1.0 if category.lower() in content.lower() else 0.0

        # 综合得分
        score = keyword_overlap * 0.5 + theme_match * 0.3 + content_match * 0.2
        return score

    def _refine_category_name(self, theme: str, keywords: List[str]) -> str:
        """优化分类名称"""
        # 分类名称映射（统一命名）
        name_mapping = {
            '模型架构': '模型文档',
            '训练优化': '训练优化',
            '微调技术': '参数高效微调',
            '量化压缩': '量化技术',
            '推理部署': '推理部署',
            '框架工具': '框架工具',
            '应用任务': '应用任务',
        }

        base_name = name_mapping.get(theme, theme)

        # 如果有特定的模型/技术关键词，可以创建更具体的分类
        specific_models = {
            'gpt', 'llama', 'bert', 'vit', 'whisper', 'mistral', 'qwen'
        }

        for keyword in keywords:
            if keyword in specific_models:
                # 检查是否应该创建模型特定的分类
                if '模型' in base_name or '架构' in base_name:
                    return f"{keyword.upper()}模型"

        return base_name

    def _calculate_confidence(self, keywords: List[str], themes: List[str],
                             suggested_category: str) -> float:
        """计算分类置信度"""
        if not keywords and not themes:
            return 0.3  # 低置信度

        # 关键词数量越多，置信度越高
        keyword_score = min(len(keywords) / 5.0, 1.0)

        # 主题匹配度
        theme_score = 1.0 if themes else 0.5

        return (keyword_score + theme_score) / 2

    def create_category(self, category_name: str, description: str = "",
                       keywords: List[str] = None) -> bool:
        """创建新分类"""
        if category_name in self.index_data['categories']:
            return False  # 分类已存在

        self.index_data['categories'][category_name] = {
            'name': category_name,
            'description': description,
            'keywords': keywords or [],
            'doc_count': 0,
            'created_at': datetime.now().isoformat()
        }

        # 更新关键词映射
        if keywords:
            self.index_data['category_keywords'][category_name] = keywords

        # 记录演进历史
        self._record_evolution('create', category_name, {
            'description': description,
            'keywords': keywords
        })

        self._save_index()
        self._save_evolution_history()
        return True

    def merge_categories(self, target_category: str, source_categories: List[str],
                        new_name: Optional[str] = None) -> bool:
        """合并分类"""
        if target_category not in self.index_data['categories']:
            return False

        final_name = new_name or target_category

        # 合并文档
        for doc in self.index_data['documents']:
            if doc['category'] in source_categories:
                doc['category'] = final_name

        # 合并关键词
        merged_keywords = set(self.index_data['categories'][target_category].get('keywords', []))
        for source_cat in source_categories:
            if source_cat in self.index_data['categories']:
                merged_keywords.update(
                    self.index_data['categories'][source_cat].get('keywords', [])
                )
                # 删除源分类
                del self.index_data['categories'][source_cat]

        self.index_data['categories'][final_name]['keywords'] = list(merged_keywords)

        # 记录演进历史
        self._record_evolution('merge', final_name, {
            'merged_from': source_categories,
            'new_keywords': list(merged_keywords)
        })

        self._save_index()
        self._save_evolution_history()
        return True

    def suggest_subcategories(self, category: str) -> Dict[str, List[str]]:
        """建议子分类"""
        if category not in self.index_data['categories']:
            return {}

        # 获取该分类下的所有文档
        docs_in_category = [
            doc for doc in self.index_data['documents']
            if doc['category'] == category
        ]

        if len(docs_in_category) < 20:
            return {}  # 文档太少，不建议细分

        # 分析文档，寻找子分类模式
        subcategories = defaultdict(list)

        for doc in docs_in_category:
            # 基于文档关键词和主题进行聚类
            analysis = self.analyze_document(
                doc.get('content', ''),
                doc.get('name', '')
            )

            # 使用主题作为子分类候选
            for theme in analysis.get('themes', []):
                subcategories[f"{category}/{theme}"].append(doc['name'])

        # 只返回有足够文档的子分类建议
        return {
            subcat: docs
            for subcat, docs in subcategories.items()
            if len(docs) >= 5  # 至少5个文档才建议创建子分类
        }

    def _record_evolution(self, action: str, category: str, details: dict):
        """记录分类演进历史"""
        self.evolution_history['history'].append({
            'timestamp': datetime.now().isoformat(),
            'action': action,
            'category': category,
            'details': details
        })

    def _save_index(self):
        """保存索引文件"""
        self.index_data['generated_at'] = datetime.now().isoformat()
        with open(self.index_path, 'w', encoding='utf-8') as f:
            json.dump(self.index_data, f, ensure_ascii=False, indent=2)

    def get_category_stats(self) -> Dict:
        """获取分类统计信息"""
        stats = {
            'total_categories': len(self.index_data['categories']),
            'total_documents': len(self.index_data['documents']),
            'categories': {}
        }

        for cat_name, cat_info in self.index_data['categories'].items():
            doc_count = len([
                doc for doc in self.index_data['documents']
                if doc['category'] == cat_name
            ])
            stats['categories'][cat_name] = {
                'document_count': doc_count,
                'keywords_count': len(cat_info.get('keywords', [])),
                'created_at': cat_info.get('created_at', 'unknown')
            }

        return stats

    def find_similar_categories(self, threshold: float = 0.85) -> List[Tuple[str, str, float]]:
        """查找相似度高的分类对"""
        categories = list(self.index_data['categories'].keys())
        similar_pairs = []

        for i, cat1 in enumerate(categories):
            for cat2 in categories[i+1:]:
                # 计算名称相似度
                name_similarity = difflib.SequenceMatcher(
                    None, cat1.lower(), cat2.lower()
                ).ratio()

                # 计算关键词相似度
                keywords1 = set(self.index_data['categories'][cat1].get('keywords', []))
                keywords2 = set(self.index_data['categories'][cat2].get('keywords', []))

                if keywords1 and keywords2:
                    keyword_similarity = len(keywords1 & keywords2) / len(keywords1 | keywords2)
                else:
                    keyword_similarity = 0.0

                # 综合相似度
                total_similarity = (name_similarity + keyword_similarity) / 2

                if total_similarity >= threshold:
                    similar_pairs.append((cat1, cat2, total_similarity))

        return sorted(similar_pairs, key=lambda x: x[2], reverse=True)


def main():
    """命令行接口"""
    import argparse

    parser = argparse.ArgumentParser(description='动态分类管理器')
    parser.add_argument('index_path', help='索引文件路径')
    parser.add_argument('--stats', action='store_true', help='显示分类统计')
    parser.add_argument('--find-similar', action='store_true', help='查找相似分类')
    parser.add_argument('--suggest-merge', action='store_true', help='建议合并的分类')

    args = parser.parse_args()

    manager = DynamicCategoryManager(args.index_path)

    if args.stats:
        stats = manager.get_category_stats()
        print(json.dumps(stats, ensure_ascii=False, indent=2))

    if args.find_similar:
        similar = manager.find_similar_categories()
        if similar:
            print("发现相似分类:")
            for cat1, cat2, similarity in similar:
                print(f"  {cat1} <-> {cat2}: {similarity:.2%}")
        else:
            print("未发现相似度高的分类")

    if args.suggest_merge:
        similar = manager.find_similar_categories(threshold=0.75)
        if similar:
            print("建议合并以下分类:")
            for cat1, cat2, similarity in similar[:5]:  # 只显示前5个建议
                print(f"  {cat1} + {cat2} (相似度: {similarity:.2%})")


if __name__ == '__main__':
    main()
