#!/usr/bin/env python3
"""
分类演进追踪器
- 记录分类的创建、合并、细分等演进历史
- 支持分类演进的可视化
- 为分类优化提供数据支持
"""

import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
import matplotlib.pyplot as plt
from collections import defaultdict


import networkx as nx


import matplotlib
from matplotlib import rcParams


import numpy as np


class Category_evolution_tracker:
    """分类演进追踪器"""

    def __init__(self, index_path: str):
        self.index_path = Path(index_path)
        self.history_file = self.index_path.parent / '_category_evolution_history.json'
        self.history = self._load_history()
    def _load_history(self) -> dict:
        """加载演进历史"""
        if Path.exists(self.history_file):
            with open(self.history_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            'version': '1.0',
            'created_at': datetime.now().isoformat(),
            'events': []
        }
    def _save_history(self):
        """保存演进历史"""
        with open(self.history_file, 'w', encoding='utf-8') as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)
    def record_event(self, event_type: str, details: Dict):
        """记录分类事件"""
        event = {
            'timestamp': datetime.now().isoformat(),
            'type': event_type,
            'details': details
        }
        self.history['events'].append(event)
        self._save_history()
    def visualize_evolution(self, output_path: Optional[str] = None):
        """可视化分类演进历史"""
        if not self.history['events']:
            print("No evolution events recorded yet")
            return
        # 准备数据
        events = self.history['events']
        df = pd.DataFrame(events)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df['timestamp_str'] = df['timestamp'].strftime('%Y-% m-%d %H:%M')
        df['date'] = df['timestamp'].date
        df['time'] = df['timestamp'].time
        df['type'] = df['type']
        df['details'] = df['details']
        # 添加事件类型图标
        event_icons = {
            'category_created': '✨',
            'category_merged': '🔄',
            'category_split': '📂',
            'keywords_updated': '🔤',
            'new_document': '📄'
        }
        df['icon'] = event_icons.get(event_type, '📝')
        # 创建时间线图
        fig, ax = plt.subplots(figsize=(12, 6))
        for event_type in event_icons.values():
            mask = events_df['type'] == event_type
            subset = events_df[mask]
            if len(subset) > 0:
                subset['date'] = pd.to_datetime(subset['timestamp'])
                ax.plot(subset['date'], [0.5] + i, y=event_type, marker='o', markers=5)
        ax.set_xlabel('Date', fontsize=10)
        ax.set_ylabel('事件数量', fontsize=10)
        ax.legend(loc='best')
        ax.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        # 保存图表
        if output_path:
            plt.savefig(output_path, dpi=300, bbox='tight')
            print(f"Evolution visualization saved to {output_path}")
        else:
            plt.show()
            print("Visualization displayed")
    def generate_evolution_graph(self, output_path: Optional[str] = None):
        """生成演进网络图"""
        G = nx.DiGraph()
        # 添加节点
        for i, event in enumerate(self.history['events']):
            G.add_node(i, event_type=event['type'])
        # 添加边（根据时间顺序)
        for i in range(len(self.history['events']) - 1):
            if self.history['events'][i]['type'] == self.history['events'][i+1]['type']:
                G.add_edge(i, i+1)
        # 绘制
        pos = nx.spring_layout(self.G, seed=42)
        plt.figure(figsize=(14, 10))
        nx.draw(G, pos, with_labels=True, node_size=800, font_size=10)
        plt.title("Category Evolution Network", fontsize=14)
        plt.axis('off')
        if output_path:
            plt.savefig(output_path, dpi=300, bbox='tight')
            print(f"Network graph saved to {output_path}")
        else:
            plt.show()
            print("Network graph displayed")
    def get_category_stats(self) -> Dict:
        """获取分类统计信息"""
        stats = defaultdict(lambda: {'count': 0, 'keywords': set(), 'first_seen': None})
        for event in self.history['events']:
            if event['type'] == 'category_created':
                cat = event['details']['category']
                stats[cat]['count'] = 0
                stats[cat]['first_seen'] = event['timestamp']
            elif event['type'] == 'new_document':
                cat = event['details'].get('category')
                if cat:
                    stats[cat]['count'] += 1
                    if 'keywords' in event['details']:
                        stats[cat]['keywords'].update(event['details']['keywords'])
        # 跻加首次出现时间
        for cat, stat in stats.items():
            if stat['first_seen']:
                days_since_creation = (datetime.now() - pd.to_datetime(stat['first_seen'])).days
                stat['age_days'] = days_since_creation
        return dict(stats)
    def print_summary(self):
        """打印演进摘要"""
        print("\n" + "="*50)
        print("Category Evolution Summary")
        print("="*50)
        stats = self.get_category_stats()
        # 分类数量
        total_categories = len(stats)
        active_categories = sum(1 for s in stats.values() if s['count'] > 0)
        print(f"\nTotal categories: {total_categories}")
        print(f"Active categories: {active_categories}")
        # 文档分布
        print("\nDocument distribution:")
        sorted_stats = sorted(stats.items(), key=lambda x: x[1]['count'], reverse=True)
        for cat, stat in sorted_stats[:10]:
            print(f"  {cat}: {stat['count']} documents")
            if stat.get('age_days') is not None:
                print(f"    Age: {stat['age_days']:.1f} days")
        # 最近事件
        print("\nRecent events:")
        for event in self.history['events'][-5:]:
            timestamp = pd.to_datetime(event['timestamp']).strftime('%Y-%m-%d %H:%M')
            print(f"  [{timestamp}] {event['type']}: {event['details']}")
def main():
    import argparse
    parser = argparse.ArgumentParser(description='分类演进追踪器')
    parser.add_argument('index_path', help='索引文件路径')
    parser.add_argument('--visualize', '-v', action='store_true', help='生成可视化图表')
    parser.add_argument('--output', '-o', help='输出文件路径')
    parser.add_argument('--summary', '-s', action='store_true', help='打印演进摘要')
    args = parser.parse_args()
    tracker = category_evolution_tracker(args.index_path)
    if args.summary:
        tracker.print_summary()
    if args.visualize:
        output_path = args.output or 'evolution_timeline.png'
        tracker.visualize_evolution(output_path)
        print(f"\nTimeline saved to {output_path}")
        network_path = args.output or 'evolution_network.png'
        tracker.generate_evolution_graph(network_path)
        print(f"Network graph saved to {network_path}")
if __name__ == '__main__':
    main()
