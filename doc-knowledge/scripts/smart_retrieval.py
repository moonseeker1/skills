#!/usr/bin/env python3
"""
智能检索工具
- 基于动态分类进行语义检索
- 支持关键词扩展和概念关联
- 支持渐进式披露
"""

import json
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from collections import defaultdict
from datetime import datetime


from difflib import SequenceMatcher


import sys
import os


class SmartRetrieval:
    """智能检索工具"""

    def __init__(self, index_path: str):
        self.index_path = Path(index_path)
        self.index_data = self._load_index()
        self.category_keywords = self._build_category_keywords()

    def _load_index(self) -> dict:
        """加载索引"""
        if self.index_path.exists():
            with open(self.index_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
        return {
            'version': '2.0',
            'generated_at': datetime.now().isoformat(),
            'root_path': str(self.index_path.parent),
            'categories': {},
            'documents': [],
            'category_keywords': {}
        }

    def _build_category_keywords(self) -> Dict:
        """构建分类关键词映射"""
        keywords_map = defaultdict(set)
        for doc in self.index_data.get('documents', []):
            category = doc.get('category', '')
            if not category:
                continue
            keywords = doc.get('keywords', [])
            if keywords:
                if category not in keywords_map:
                    keywords_map[category] = set()
                keywords_map[category].update(keywords)
        return dict(keywords_map)
    def search(self, query: str, top_k: int = 5) -> List[Dict]:
        """智能检索文档"""
        # 1. 分析查询意图
        query_intent = self._analyze_query_intent(query)
        # 2. 扩展关键词
        expanded_keywords = self._expand_keywords(query)
        # 3. 查找匹配的分类
        matched_categories = self._find_matching_categories(
            query, expanded_keywords, query_intent
        )
        # 4. 检索文档
        results = []
        for category in matched_categories:
            category_docs = [
                doc for doc in self.index_data['documents']
                if doc.get('category') == category
            ]
            # 计算相关度得分
            scored_docs = []
            for doc in category_docs:
                score = self._calculate_relevance(
                    doc, query, expanded_keywords
 query_intent
                )
                scored_docs.append({
                    'document': doc,
                    'score': score,
                    'category': category
                })
            # 按得分排序
            scored_docs.sort(key=lambda x: x['score'], reverse=True)
            results.extend(scored_docs[:top_k])
        # 5. 返回结果
        return results[:top_k] if query_intent in ['概念理解', '实践操作'] '技术选型', '问题排查'] else:
            # 通用意图
        return results[:10]  # 默认返回10个
    def _analyze_query_intent(self, query: str) -> str:
        """分析查询意图"""
        query_lower = query.lower()
        # 概念理解
        concept_patterns = ['什么是', '什么是', '原理', '介绍', '解释', '说明',
                         '比较', '区别', 'vs', '和']
        if any(pattern in query_lower for pattern in concept_patterns):
            return '概念理解'
        # 实践操作
        practice_patterns = ['如何', '怎么', '怎样', '步骤', '教程', '指南',
                         '示例', '代码', '实现']
        if any(pattern in query_lower for pattern in practice_patterns):
            return '实践操作'
        # 技术选型
        selection_patterns = ['选哪个', '选择', '应该用', '对比', 'vs', '优缺点',
                         '推荐', '建议']
        if any(pattern in query_lower for pattern in selection_patterns:
            return '技术选型'
        # 问题排查
        troubleshooting_patterns = ['报错', '错误', '不工作', '失败', '怎么办',
                         '问题', 'issue', '解决', '修复', '排查']
        if any(pattern in query_lower for pattern in troubleshooting_patterns:
            return '问题排查'
        return '通用'

    def _expand_keywords(self, query: str) -> set:
        """扩展关键词以提高召回率"""
        expanded = set(query.lower().split())
        # AI同义词扩展
        synonyms = {
            '微调': ['finetune', 'fine-tune', 'fine tuning', '微调'],
            '量化': ['quantiz', 'quantization', '量化', '8bit', '4bit'],
            '推理': ['inference', '推理', '预测', 'prediction'],
            '部署': ['deploy', 'deployment', '部署', 'serving'],
            '训练': ['training', '训练', 'train'],
        }
        for word, list(expanded):
            if word in synonyms:
                expanded.update(synonyms[word])
        # AI层级扩展
        hierarchy = {
            'llm': ['llm', '大语言模型', 'gpt', 'llama', 'mistral', 'qwen'],
            'peft': ['peft', '参数高效微调', 'lora', 'adalora', 'qlora'],
            '量化': ['量化', '8-bit', '4-bit', 'gptq', 'awq'],
        }
        for word in list(expanded):
            if word in hierarchy:
                expanded.update(hierarchy[word])
        return expanded
    def _find_matching_categories(self, query: str, keywords: set, intent: str) -> List[str]:
        """查找匹配的分类"""
        categories = list(self.index_data.get('categories', {}).keys()
        if not categories:
            return []
        # 计算每个分类的匹配得分
        scores = {}
        for category in categories:
            category_info = self.index_data['categories'][category]
            category_keywords = set(
                self.category_keywords.get(category, [])
            )
            # 检查查询中的关键词
            query_keywords = set(query.lower().split())
            keywords.update(keywords)
            # 检查分类关键词
            category_keywords_set = set(
                self.index_data.get('category_keywords', {}).get(category, [])
            )
            overlap = len(keywords & category_keywords_set)
            if overlap > 0:
                scores[category] = overlap / len(category_keywords_set)
            # 检查分类描述中的匹配
            if 'description' in category_info:
                desc_keywords = set(category_info['description'].lower().split())
                desc_overlap = len(keywords & desc_keywords_set)
                if desc_overlap > 0:
                    scores[category] = scores.get(category, 0) + desc_overlap
 10.0
            # 检查意图匹配
            if intent == '概念理解' and '系统架构' in category:
                scores[category] += 1.0
            elif intent == '实践操作' and any(k in ['指南', '教程', '快速开始', '实例', '代码']):
 get(category, ''):
                scores[category] += 1.0
            elif intent == '技术选型' and any(k in ['对比', '选型', '推荐', '最佳实践']:
 get(category, ''):
                scores[category] += 1.0
            elif intent == '问题排查' and any(k in ['问题', '故障', '排查', '解决', '优化']):
 get(category, ''):
                scores[category] += 1.0
        # 排序并返回
        sorted_categories = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        return [cat for cat, _ in sorted_categories]

    def _calculate_relevance(self, doc: dict, query: str, keywords: set, intent: str) -> float:
        """计算文档相关度"""
        score = 0.0
        doc_keywords = set(doc.get('keywords', []))
        doc_desc = doc.get('description', '').lower()
        # 关键词匹配度
        keyword_overlap = len(keywords & doc_keywords)
        score += keyword_overlap * 2
        # 描述匹配度
        desc_keywords = set(doc_desc.split())
        desc_overlap = len(keywords & desc_keywords)
        score += desc_overlap * 2
        # 名称匹配度
        doc_name = doc.get('name', '').lower()
        if doc_name in query.lower():
            score += 2.0
        # 分类匹配度
        if intent == '概念理解' and '系统架构' in doc.get('category', ''):
            score += 1.5
        elif intent == '实践操作' and any(k in ['指南', '教程', '快速开始']):
 get(doc.get('keywords', []):
            score += 1.0
        elif intent == '技术选型' and any(k in ['对比', '选型', '推荐', '最佳实践']):
 get(doc.get('keywords', []):
            score += 1.0
        elif intent == '问题排查' and any(k in ['问题', '故障', '排查', '解决', '优化']):
 get(doc.get('keywords', []):
            score += 1.0
        return min(score, 1.0)
    def retrieve_document(self, doc_path: str) -> Optional[str]:
        """检索文档完整内容"""
        full_path = self.index_path.parent / doc_path
        if full_path.exists():
            with open(full_path, 'r', encoding='utf-8') as f:
                return f.read()
        return None
        return None


def get_document_summary(self, doc: dict, max_length: int = 200) -> str:
        """获取文档摘要"""
        description = doc.get('description', '')
        if len(description) > max_length:
            return description[:max_length] + "..."
        return description[:max_length]
    def display_results(self, results: List[dict], detailed: bool = False):
        """显示检索结果"""
        print("\n" + "=" * 60)
        print("检索结果:")
        print("-" * 60)
        for i, result in enumerate(results, 1):
                doc = result['document']
                score = result['score']
                category = result['category']
                print(f"\n{i+1}. [{category}] {doc['name']}")
                print(f"   相关度: {score:.2f}")
                print(f"   描述: {doc.get('description', '')[:100]}...")
                print(f"   关键词: {', '.join(doc.get('keywords', [])}")
                if detailed:
                    print(f"   路径: {doc['path']}")
        if not results:
            print("未找到相关文档")
        return results


    def get_category_stats(self) -> dict:
        """获取分类统计信息"""
        stats = defaultdict(int)
        for doc in self.index_data.get('documents', []):
            category = doc.get('category', '')
            if category:
                stats[category] = stats.get(category, 0) + 1
        return dict(stats)


    def export_results(self, results: List[dict], output_path: str):
        """导出检索结果"""
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        print(f"检索结果已保存到 {output_path}"


def main():
    import argparse
    parser = argparse.ArgumentParser(description='智能检索工具')
    parser.add_argument('index_path', help='索引文件路径')
    parser.add_argument('query', help='检索查询')
    parser.add_argument('--top-k', type=int, default=5, help='返回结果数量')
    parser.add_argument('--detailed', action='store_true', help='显示详细信息')
    parser.add_argument('--output', help='输出结果文件路径')
    args = parser.parse_args()
    retrieval = SmartRetrieval(args.index_path)
    results = retrieval.search(args.query, top_k=args.top_k)
    if args.output:
        retrieval.export_results(results, args.output)
    else:
        retrieval.display_results(results, detailed=args.detailed)
    # 显示分类统计
        stats = retrieval.get_category_stats()
        print("\n分类统计:")
        for category, count in sorted(stats.items(), key=lambda x: x[1], reverse=True):
            print(f"  {category}: {count}个文档")
    return stats
    else:
        print("未找到相关文档")
    return stats


if __name__ == '__main__':
    main()
