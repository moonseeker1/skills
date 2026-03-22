# 使用示例

本文档提供 `doc-knowledge-manager` 的完整使用示例。

## 示例1: 初始化AI知识库

假设你有一堆AI相关的Markdown文档散落在各个目录中。

### 步骤1: 批量导入

```bash
# 假设你的文档在 ./ai-docs/ 目录
python scripts/batch_process.py ./ai-docs ./knowledge-base

# 输出示例：
# 找到 47 个markdown文件
# 进度: 100/47
# 处理完成! 共处理 47 个文档
# 索引已保存到 ./knowledge-base/_index.json
```

### 步骤2: 查看初始分类

```bash
python scripts/knowledge_manager.py ./knowledge-base/_index.json stats

# 输出示例：
# ============================================================
# 知识库统计
# ============================================================
#
# 总分类数: 6
# 总文档数: 47
#
# 分类详情:
#   大语言模型:
#     - 文档数: 15
#     - 关键词数: 8
#     - 创建时间: 2024-01-15T10:00:00
#   参数高效微调:
#     - 文档数: 12
#     - 关键词数: 6
#   ...
```

### 步骤3: 优化分类体系

```bash
python scripts/knowledge_manager.py ./knowledge-base/_index.json optimize

# 输出示例：
# ============================================================
# 优化分类体系
# ============================================================
#
# [1/3] 检查相似分类...
#
# 发现 2 对相似分类:
#   大语言模型 <-> LLM文档 (相似度: 85.50%)
#   是否合并? (y/n/skip): y
#   合并后的名称 (默认: 大语言模型): [回车]
#   ✓ 已合并为: 大语言模型
#
# [2/3] 检查是否需要细分...
#
#   分类 '参数高效微调' 包含较多文档，建议细分:
#     - 参数高效微调/LoRA: 8 个文档
#     - 参数高效微调/QLoRA: 4 个文档
#   是否创建子分类? (y/n): y
#   ✓ 子分类创建功能开发中...
#
# [3/3] 生成优化报告...
#   ✓ 优化报告已生成: ./knowledge-base/optimization_report.md
```

## 示例2: 添加新AI文档

假设你写了一篇关于 **Mixtral 8x7B** 模型的技术文档。

### 步骤1: 添加文档

```bash
python scripts/knowledge_manager.py ./knowledge-base/_index.json add mixtral-guide.md

# 输出示例：
# ============================================================
# 添加文档: mixtral-guide.md
# ============================================================
#
# [1/4] 生成AI专用元数据...
#   - 分类建议: 大语言模型
#   - AI领域: Mixtral, MoE, 大语言模型
#   - 难度等级: 中级
#
# [2/4] 动态分类分析...
#   - 推荐分类: 大语言模型
#   - 置信度: 85.00%
#   - 检测到的主题: 大语言模型, MoE架构
#
# [3/4] 保存文档...
#   ✓ 文档已保存到: ./knowledge-base/大语言模型/mixtral-guide.md
#
# [4/4] 更新索引...
#   ✓ 索引已更新
#
# ✅ 文档添加完成!
```

### 步骤2: 查看生成的元数据

```bash
head -20 ./knowledge-base/大语言模型/mixtral-guide.md

# 输出示例：
# ---
# name: Mixtral 8x7B 使用指南
# description: 详细介绍Mixtral 8x7B模型的架构、部署和使用方法，包括MoE机制、性能对比、应用场景等
# keywords: [mixtral, moe, 大语言模型, mixture-of-experts, 部署]
# category: 大语言模型
# ai_domain: [大语言模型, MoE架构]
# model_types: [LLM, Mixtral]
# frameworks: [PyTorch, Transformers]
# techniques: [MoE, 推理优化]
# difficulty: 中级
# prerequisites: [PyTorch基础, Transformers库, 了解Transformer架构]
# related_tasks: [文本生成, 对话系统, 模型部署]
# ---
#
# # Mixtral 8x7B 完整使用指南
# ...
```

## 示例3: 智能检索

### 场景1: 概念理解

```bash
python scripts/knowledge_manager.py ./knowledge-base/_index.json search "什么是LoRA？和全量微调有什么区别？"

# 输出示例：
# ============================================================
# 检索: 什么是LoRA？和全量微调有什么区别？
# ============================================================
#
# 找到 5 个相关文档:
#
# 1. [参数高效微调] LoRA参数高效微调技术详解
#    相关度: 0.92
#    描述: 深入介绍LoRA(Low-Rank Adaptation)技术的原理、实现和应用场景...
#    关键词: lora, peft, 微调, 参数高效, 低秩分解
#
# 2. [参数高效微调] 全量微调 vs 参数高效微调对比
#    相关度: 0.87
#    描述: 对比全量微调和PEFT方法的优劣、适用场景、资源需求...
#    关键词: 全量微调, peft, 对比, 性能
#
# 3. [参数高效微调] PEFT技术概览
#    相关度: 0.75
#    描述: PEFT(参数高效微调)技术的全面介绍，包括LoRA、AdaLoRA、IA3等方法...
#    关键词: peft, lora, adalora, ia3
```

### 场景2: 实践操作

```bash
python scripts/knowledge_manager.py ./knowledge-base/_index.json search "如何用4-bit量化加载LLaMA-2-70B"

# 输出示例：
# ============================================================
# 检索: 如何用4-bit量化加载LLaMA-2-70B
# ============================================================
#
# 找到 5 个相关文档:
#
# 1. [量化技术] 4-bit量化加载大模型指南
#    相关度: 0.95
#    描述: 详细介绍如何使用bitsandbytes进行4-bit量化加载，包括NF4、双重量化等技术...
#    关键词: 4-bit, 量化, bitsandbytes, bnb, 大模型
#
# 2. [大语言模型] LLaMA-2模型使用说明
#    相关度: 0.88
#    描述: LLaMA-2系列模型的完整使用指南，包括加载、推理、微调等...
#    关键词: llama, llama-2, 大语言模型, meta
#
# 3. [推理部署] 大模型推理内存优化
#    相关度: 0.82
#    描述: 介绍大模型推理时的各种内存优化技术，包括量化、KV Cache等...
#    关键词: 推理, 内存优化, 量化, kv cache
```

### 场景3: 问题排查

```bash
python scripts/smart_retrieval.py ./knowledge-base/_index.json "LoRA训练时显存不足怎么办" --detailed

# 输出示例：
# ============================================================
# 检索结果:
# ------------------------------------------------------------
#
# 1. [参数高效微调] LoRA常见问题排查
#    相关度: 0.89
#    描述: LoRA使用过程中的常见问题和解决方案...
#    关键词: lora, 问题, 排查, oom, 显存
#    路径: 参数高效微调/lora-troubleshooting.md
#
# 2. [训练优化] 显存优化技巧
#    相关度: 0.85
#    描述: 深度学习训练中的显存优化方法大全...
#    关键词: 显存, 优化, gradient checkpointing, mixed precision
#    路径: 训练优化/memory-optimization.md
#
# 3. [量化技术] QLoRA量化微调方法
#    相关度: 0.78
#    描述: QLoRA结合量化和LoRA实现更省显存的微调...
#    关键词: qlora, 量化, 微调, 显存
#    路径: 量化技术/qlora.md
```

## 示例4: 分类演进追踪

### 查看演进历史

```bash
python scripts/category_evolution_tracker.py ./knowledge-base/_index.json --summary

# 输出示例：
# ============================================================
# Category Evolution Summary
# ============================================================
#
# Total categories: 8
# Active categories: 7
#
# Document distribution:
#   大语言模型: 16 documents
#     Age: 45.2 days
#   参数高效微调: 13 documents
#     Age: 30.5 days
#   量化技术: 8 documents
#     Age: 25.3 days
#   ...
#
# Recent events:
#   [2024-01-20 14:30] new_document: {'document': 'mixtral-guide.md', 'category': '大语言模型', 'keywords': [...]}
#   [2024-01-20 10:15] category_created: {'category': '多模态模型', 'description': '...', 'keywords': [...]}
#   [2024-01-19 16:45] category_merged: {'merged_from': ['LLM文档'], 'new_keywords': [...]}
```

### 生成可视化

```bash
python scripts/category_evolution_tracker.py ./knowledge-base/_index.json --visualize --output evolution.png

# 输出示例：
# Evolution visualization saved to evolution.png
# Network graph saved to evolution_network.png
```

## 示例5: Claude Code中自动使用

当你在Claude Code中提问AI相关问题时，skill会自动检索知识库：

**用户**: "我想了解如何使用PEFT微调BERT模型"

**Claude Code自动执行**:
```python
# 1. 识别意图: 实践操作型
# 2. 扩展关键词: ["PEFT", "微调", "BERT", "finetune", "参数高效"]
# 3. 动态检索
results = retrieval.search("如何使用PEFT微调BERT模型", top_k=5)

# 4. 读取相关文档
docs = [read_doc(r['path']) for r in results]

# 5. 生成答案
answer = generate_answer(docs, user_query, intent="实践操作")
```

**返回答案**:
```markdown
## 使用PEFT微调BERT模型

### 快速开始

**1. 安装依赖**
```bash
pip install transformers peft datasets
```

**2. 基础代码**
```python
from transformers import AutoModelForSequenceClassification
from peft import get_peft_model, LoraConfig

# 加载BERT模型
model = AutoModelForSequenceClassification.from_pretrained("bert-base-uncased")

# 配置LoRA
peft_config = LoraConfig(
    task_type="SEQ_CLS",
    r=8,
    lora_alpha=32,
    lora_dropout=0.1
)

# 应用PEFT
model = get_peft_model(model, peft_config)
```

### 相关文档
- 📄 [PEFT微调BERT实战](参数高效微调/peft-bert.md) - 完整教程
- 📄 [LoRA参数配置指南](参数高效微调/lora-config.md) - 参数调优
- 📄 [BERT模型微调最佳实践](大语言模型/bert-finetune.md) - 最佳实践
```

## 示例6: 复杂检索场景

### 多文档融合答案

**用户**: "BERT、RoBERTa和DeBERTa哪个好？我该选哪个？"

**系统检索策略**:
```python
# 识别意图: 技术选型型
# 关键词: ["BERT", "RoBERTa", "DeBERTa", "对比", "选型"]

# 检索多个文档:
# 1. BERT模型文档 - 了解BERT特点
# 2. RoBERTa模型文档 - 了解RoBERTa改进
# 3. DeBERTa模型文档 - 了解DeBERTa创新
# 4. 编码器模型对比 - 综合对比分析

# 融合答案:
```

**返回答案**:
```markdown
## BERT vs RoBERTa vs DeBERTa - 如何选择？

### 快速对比

| 模型 | 发布时间 | 主要创新 | 性能提升 | 训练数据 |
|-----|---------|---------|---------|---------|
| BERT | 2018 | MLM+NSP预训练 | 基准 | 16GB |
| RoBERTa | 2019 | 优化训练策略 | +2-5% | 160GB |
| DeBERTa | 2020 | 解耦注意力机制 | +5-10% | 78GB |

### 详细对比

**BERT**
- ✅ 生态成熟，社区支持好
- ✅ 预训练模型丰富
- ❌ 训练策略不是最优

**RoBERTa**
- ✅ 训练更充分
- ✅ 性能稳定提升
- ❌ 需要更多资源

**DeBERTa**
- ✅ 性能最优
- ✅ 创新的注意力机制
- ❌ 相对较新，生态较小

### 选型建议

**选BERT**：
- 需要稳定可靠的基线
- 社区支持和资源丰富很重要
- 计算资源有限

**选RoBERTa**：
- 需要更好的性能
- 有足够的计算资源
- 想要更robust的模型

**选DeBERTa**：
- 追求最佳性能
- 处理复杂NLP任务
- 可以接受较新的技术

### 相关资源
- 📄 [BERT vs RoBERTa vs DeBERTa详细对比](编码器模型/encoder-comparison.md)
- 📄 [编码器模型选型指南](编码器模型/encoder-selection.md)
```

## 高级用法

### 自定义分类规则

在添加文档时跳过自动分类：

```bash
python scripts/knowledge_manager.py _index.json add doc.md --no-auto
```

### 批量处理限制

测试时限制处理数量：

```bash
python scripts/batch_process.py ./docs ./output --limit 10
```

### 调整检索数量

```bash
python scripts/smart_retrieval.py _index.json "查询" --top-k 10
```

### 导出检索结果

```bash
python scripts/smart_retrieval.py _index.json "LoRA" --output results.json
```

## 常见问题

### Q: 如何处理分类错误？

A: 运行优化工具，系统会建议合并相似分类：

```bash
python scripts/knowledge_manager.py _index.json optimize
```

### Q: 如何查看某个分类的详细信息？

A: 使用stats命令查看：

```bash
python scripts/knowledge_manager.py _index.json stats
```

### Q: 检索结果不准确怎么办？

A:
1. 检查关键词是否正确
2. 尝试使用更具体的查询
3. 使用 `--detailed` 模式查看更多信息
4. 考虑优化分类体系

### Q: 如何备份知识库？

A: 简单复制整个目录即可：

```bash
cp -r ./knowledge-base ./knowledge-base-backup
```

### Q: 支持哪些文档格式？

A: 目前只支持Markdown (`.md`) 文件。其他格式需要先转换为Markdown。

## 最佳实践

1. **定期优化** - 每周运行一次分类优化
2. **备份索引** - 重要修改前备份 `_index.json`
3. **渐进式处理** - 不要一次性导入太多文档
4. **人工审核** - 自动分类后检查关键文档
5. **保留历史** - 不要删除演进追踪文件
6. **关键词质量** - 为重要文档手动优化关键词
7. **分类粒度** - 保持分类数量在5-15个之间

## 获取帮助

每个工具都支持 `--help` 参数：

```bash
python scripts/knowledge_manager.py --help
python scripts/batch_process.py --help
python scripts/smart_retrieval.py --help
python scripts/category_evolution_tracker.py --help
```
