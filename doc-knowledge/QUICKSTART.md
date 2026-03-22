# 快速入门指南

5分钟快速上手 AI知识库管理工具

## 🎯 三步开始

### 1️⃣ 安装检查

```bash
# 确认Python环境（Python 3.6+）
python --version

# 可选：安装可视化依赖
pip install matplotlib networkx pandas
```

### 2️⃣ 初始化知识库

```bash
# 处理你的文档目录
python scripts/batch_process.py ./your-docs ./knowledge-base

# 查看生成的分类
python scripts/knowledge_manager.py ./knowledge-base/_index.json stats
```

### 3️⃣ 开始使用

```bash
# 添加新文档
python scripts/knowledge_manager.py ./knowledge-base/_index.json add new-doc.md

# 智能检索
python scripts/knowledge_manager.py ./knowledge-base/_index.json search "LoRA微调"

# 优化分类
python scripts/knowledge_manager.py ./knowledge-base/_index.json optimize
```

## 💡 核心概念

### 动态分类

**不是固定的分类，而是随知识增长的活系统**

```
初始: [模型文档/]
  ↓
10个文档后: [大语言模型/, 视觉模型/]
  ↓
50个文档后: [模型/大语言模型/GPT/, 模型/大语言模型/LLaMA/]
```

### AI元数据

**自动识别AI特征**

```yaml
---
name: GPT-4技术详解
ai_domain: [大语言模型]
model_types: [GPT-4, Multimodal]
frameworks: [PyTorch, Transformers]
techniques: [RLHF, 指令微调]
difficulty: 高级
prerequisites: [深度学习基础, NLP经验]
---
```

### 智能检索

**理解问题意图**

```
"什么是LoRA？" → 概念理解型
    ↓
返回: 原理说明、对比分析、应用场景

"如何微调LLaMA？" → 实践操作型
    ↓
返回: 快速开始、代码示例、参数配置
```

## 📊 常用命令速查

| 任务 | 命令 |
|------|------|
| 批量导入 | `python scripts/batch_process.py <输入> <输出>` |
| 添加文档 | `python scripts/knowledge_manager.py _index.json add <文档>` |
| 检索 | `python scripts/knowledge_manager.py _index.json search "查询"` |
| 统计 | `python scripts/knowledge_manager.py _index.json stats` |
| 优化 | `python scripts/knowledge_manager.py _index.json optimize` |
| 演进历史 | `python scripts/category_evolution_tracker.py _index.json --summary` |

## 🎨 最佳实践

### ✅ 推荐做法

1. **渐进式导入** - 先导入少量文档测试，确认效果后再批量处理
2. **定期优化** - 每周运行一次优化命令
3. **人工审核** - 关键文档添加后人工检查分类
4. **保留历史** - 不要删除演进历史文件

### ❌ 避免做法

1. **一次性导入过多** - 避免一次处理上千个文档
2. **忽略优化** - 长期不优化会导致分类混乱
3. **删除原始文档** - 保留原始文档作为备份
4. **跳过元数据** - 元数据是检索的基础

## 🚨 常见问题

### Q: 分类不准确怎么办？

**A**: 运行优化命令，工具会自动检测相似分类并建议合并。你也可以手动指定分类。

### Q: 如何处理非AI文档？

**A**: 工具会自动识别非AI文档并归入"其他文档"分类，你可以手动调整。

### Q: 检索结果不理想？

**A**:
1. 检查关键词是否准确
2. 尝试不同的表达方式
3. 使用更具体的查询
4. 检查文档元数据是否完整

### Q: 如何迁移现有知识库？

**A**:
```bash
# 1. 导出现有索引
cp _index.json _index.json.backup

# 2. 重新处理所有文档
python scripts/batch_process.py ./docs ./new-knowledge-base

# 3. 对比两个索引
diff _index.json.backup new-knowledge-base/_index.json
```

## 📚 进阶技巧

### 1. 自定义分类规则

编辑 `dynamic_category_manager.py` 中的 `AI_DOMAIN_KEYWORDS` 添加你的领域关键词。

### 2. 调整检索权重

编辑 `smart_retrieval.py` 中的 `_calculate_relevance` 方法调整评分策略。

### 3. 批量更新元数据

```bash
# 重新生成所有文档的AI元数据
for file in knowledge-base/**/*.md; do
    python scripts/ai_metadata_generator.py "$file"
done
```

### 4. 导出分类报告

```bash
# 生成详细的分类分析报告
python scripts/category_evolution_tracker.py _index.json --summary > report.txt
```

## 🔗 相关资源

- [完整文档](./README.md)
- [AI检索指南](./references/ai-retrieval-guide.md)
- [通用检索指南](./references/retrieval-guide.md)
- [使用示例](./scripts/EXAMPLES.md)

## 💬 获取帮助

遇到问题？按以下顺序排查：

1. 查看本指南的常见问题部分
2. 阅读 [完整文档](./README.md)
3. 查看 [使用示例](./scripts/EXAMPLES.md)
4. 检查工具的 `--help` 输出

```bash
python scripts/knowledge_manager.py --help
python scripts/smart_retrieval.py --help
```

---

**开始构建你的AI知识库吧！** 🚀
