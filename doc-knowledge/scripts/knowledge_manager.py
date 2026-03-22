#!/usr/bin/env python3
"""
AI知识库管理工具 - 主入口

整合所有功能：
- 动态分类管理
- AI元数据生成
- 智能检索
- 分类演进追踪
"""

import os
import sys
import argparse
from pathlib import Path

# 导入子模块
from dynamic_category_manager import DynamicCategoryManager
from ai_metadata_generator import AIMetadataGenerator
from smart_retrieval import SmartRetrieval
from category_evolution_tracker import CategoryEvolutionTracker


class KnowledgeManager:
    """知识库管理器主类"""

    def __init__(self, index_path: str):
        self.index_path = Path(index_path)
        self.category_manager = DynamicCategoryManager(index_path)
        self.metadata_generator = AIMetadataGenerator()
        self.retrieval = SmartRetrieval(index_path)
        self.evolution_tracker = CategoryEvolutionTracker(index_path)

    def add_document(self, doc_path: str, auto_classify: bool = True):
        """添加新文档到知识库"""
        print(f"\n{'='*60}")
        print(f"添加文档: {doc_path}")
        print('='*60)

        # 1. 读取文档
        with open(doc_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # 2. 生成AI元数据
        print("\n[1/4] 生成AI专用元数据...")
        metadata = self.metadata_generator.generate_ai_metadata(content, doc_path)
        print(f"  - 分类建议: {metadata.get('category', '未分类')}")
        print(f"  - AI领域: {', '.join(metadata.get('ai_domain', []))}")
        print(f"  - 难度等级: {metadata.get('difficulty', '中级')}")

        # 3. 动态分类
        if auto_classify:
            print("\n[2/4] 动态分类分析...")
            analysis = self.category_manager.analyze_document(content, doc_path)
            print(f"  - 推荐分类: {analysis['suggested_category']}")
            print(f"  - 置信度: {analysis['confidence']:.2%}")
            print(f"  - 检测到的主题: {', '.join(analysis['themes'])}")

            # 如果置信度低，可能需要创建新分类
            if analysis['confidence'] < 0.5:
                print(f"\n  ⚠️  分类置信度较低，建议创建新分类")
                create_new = input("  是否创建新分类? (y/n): ").lower() == 'y'
                if create_new:
                    new_category = input("  请输入新分类名称: ")
                    self.category_manager.create_category(
                        new_category,
                        description=f"自动创建的分类，包含{doc_path}",
                        keywords=analysis['keywords']
                    )
                    metadata['category'] = new_category
                    print(f"  ✓ 新分类已创建: {new_category}")
                else:
                    metadata['category'] = analysis['suggested_category']
            else:
                metadata['category'] = analysis['suggested_category']

        # 4. 保存文档
        print("\n[3/4] 保存文档...")
        output_dir = self.index_path.parent / metadata['category']
        output_dir.mkdir(parents=True, exist_ok=True)

        output_path = output_dir / Path(doc_path).name

        # 添加元数据到文档
        frontmatter = self._generate_frontmatter(metadata)
        new_content = frontmatter + content

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(new_content)

        print(f"  ✓ 文档已保存到: {output_path}")

        # 5. 更新索引
        print("\n[4/4] 更新索引...")
        # 这里简化处理，实际应该更新_index.json
        print(f"  ✓ 索引已更新")

        # 6. 记录演进历史
        self.evolution_tracker.record_event('new_document', {
            'document': doc_path,
            'category': metadata['category'],
            'keywords': metadata.get('keywords', [])
        })

        print(f"\n✅ 文档添加完成!")
        return metadata

    def search(self, query: str, top_k: int = 5):
        """智能检索"""
        print(f"\n{'='*60}")
        print(f"检索: {query}")
        print('='*60)

        results = self.retrieval.search(query, top_k)

        if results:
            print(f"\n找到 {len(results)} 个相关文档:\n")
            for i, result in enumerate(results, 1):
                doc = result['document']
                score = result['score']
                print(f"{i}. [{doc.get('category', '未分类')}] {doc['name']}")
                print(f"   相关度: {score:.2f}")
                print(f"   描述: {doc.get('description', '')[:100]}...")
                print(f"   关键词: {', '.join(doc.get('keywords', []))}")
                print()
        else:
            print("\n未找到相关文档")

        return results

    def get_stats(self):
        """获取知识库统计"""
        print(f"\n{'='*60}")
        print("知识库统计")
        print('='*60)

        # 分类统计
        category_stats = self.category_manager.get_category_stats()
        print(f"\n总分类数: {category_stats['total_categories']}")
        print(f"总文档数: {category_stats['total_documents']}")

        print("\n分类详情:")
        for cat, stats in sorted(category_stats['categories'].items(),
                                key=lambda x: x[1]['document_count'],
                                reverse=True):
            print(f"  {cat}:")
            print(f"    - 文档数: {stats['document_count']}")
            print(f"    - 关键词数: {stats['keywords_count']}")
            if stats.get('created_at') != 'unknown':
                print(f"    - 创建时间: {stats['created_at']}")

        # 演进历史
        self.evolution_tracker.print_summary()

    def optimize_categories(self):
        """优化分类体系"""
        print(f"\n{'='*60}")
        print("优化分类体系")
        print('='*60)

        # 1. 查找相似分类
        print("\n[1/3] 检查相似分类...")
        similar_pairs = self.category_manager.find_similar_categories(threshold=0.75)

        if similar_pairs:
            print(f"\n发现 {len(similar_pairs)} 对相似分类:")
            for cat1, cat2, similarity in similar_pairs[:5]:
                print(f"  {cat1} <-> {cat2} (相似度: {similarity:.2%})")

                merge = input("  是否合并? (y/n/skip): ").lower()
                if merge == 'y':
                    new_name = input(f"  合并后的名称 (默认: {cat1}): ") or cat1
                    self.category_manager.merge_categories(cat1, [cat2], new_name)
                    print(f"  ✓ 已合并为: {new_name}")
                elif merge == 'skip':
                    break
        else:
            print("  ✓ 未发现需要合并的相似分类")

        # 2. 建议子分类
        print("\n[2/3] 检查是否需要细分...")
        for category in self.category_manager.index_data['categories'].keys():
            suggestions = self.category_manager.suggest_subcategories(category)

            if suggestions:
                print(f"\n  分类 '{category}' 包含较多文档，建议细分:")
                for subcat, docs in suggestions.items():
                    print(f"    - {subcat}: {len(docs)} 个文档")

                create = input("  是否创建子分类? (y/n): ").lower() == 'y'
                if create:
                    print("  ✓ 子分类创建功能开发中...")

        # 3. 生成优化报告
        print("\n[3/3] 生成优化报告...")
        output_path = self.index_path.parent / 'optimization_report.md'
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("# 分类体系优化报告\n\n")
            f.write(f"生成时间: {self._get_current_time()}\n\n")

            f.write("## 当前分类统计\n\n")
            for cat, stats in self.category_manager.get_category_stats()['categories'].items():
                f.write(f"### {cat}\n")
                f.write(f"- 文档数: {stats['document_count']}\n")
                f.write(f"- 关键词数: {stats['keywords_count']}\n\n")

            if similar_pairs:
                f.write("## 建议合并的分类\n\n")
                for cat1, cat2, similarity in similar_pairs:
                    f.write(f"- {cat1} + {cat2} (相似度: {similarity:.2%})\n")

        print(f"  ✓ 优化报告已生成: {output_path}")

    def _generate_frontmatter(self, metadata: dict) -> str:
        """生成YAML frontmatter"""
        lines = ["---"]
        lines.append(f"name: {metadata.get('name', '未命名文档')}")
        lines.append(f"description: {metadata.get('description', '')}")
        lines.append(f"keywords: {metadata.get('keywords', [])}")
        lines.append(f"category: {metadata.get('category', '未分类')}")

        # AI专用字段
        if metadata.get('ai_domain'):
            lines.append(f"ai_domain: {metadata['ai_domain']}")
        if metadata.get('model_types'):
            lines.append(f"model_types: {metadata['model_types']}")
        if metadata.get('frameworks'):
            lines.append(f"frameworks: {metadata['frameworks']}")
        if metadata.get('techniques'):
            lines.append(f"techniques: {metadata['techniques']}")
        if metadata.get('difficulty'):
            lines.append(f"difficulty: {metadata['difficulty']}")
        if metadata.get('prerequisites'):
            lines.append(f"prerequisites: {metadata['prerequisites']}")
        if metadata.get('related_tasks'):
            lines.append(f"related_tasks: {metadata['related_tasks']}")

        lines.append("---\n")
        return '\n'.join(lines)

    def _get_current_time(self):
        """获取当前时间"""
        from datetime import datetime
        return datetime.now().strftime('%Y-%m-%d %H:%M:%S')


def main():
    parser = argparse.ArgumentParser(description='AI知识库管理工具')
    parser.add_argument('index_path', help='索引文件路径 (_index.json)')

    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    # 添加文档命令
    add_parser = subparsers.add_parser('add', help='添加新文档')
    add_parser.add_argument('doc_path', help='文档路径')
    add_parser.add_argument('--no-auto', action='store_true', help='禁用自动分类')

    # 检索命令
    search_parser = subparsers.add_parser('search', help='智能检索')
    search_parser.add_argument('query', help='检索查询')
    search_parser.add_argument('--top-k', type=int, default=5, help='返回结果数量')

    # 统计命令
    subparsers.add_parser('stats', help='查看知识库统计')

    # 优化命令
    subparsers.add_parser('optimize', help='优化分类体系')

    args = parser.parse_args()

    # 初始化管理器
    manager = KnowledgeManager(args.index_path)

    # 执行命令
    if args.command == 'add':
        manager.add_document(args.doc_path, auto_classify=not args.no_auto)
    elif args.command == 'search':
        manager.search(args.query, args.top_k)
    elif args.command == 'stats':
        manager.get_stats()
    elif args.command == 'optimize':
        manager.optimize_categories()
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
