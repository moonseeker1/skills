# 元数据格式规范

本文档详细说明AI文档元数据的格式、字段含义和生成规则。

## 元数据结构

### 基础元数据（所有文档通用）

```yaml
---
name: 文档标题
description: 文档描述（100-200字）
keywords: [关键词1, 关键词2, 关键词3]
category: 分类名称
---
```

### AI专用元数据（AI文档专用）

```yaml
---
# 基础字段
name: LoRA参数高效微调技术详解
description: 深入介绍LoRA(Low-Rank Adaptation)技术的原理、实现和应用场景，包括数学基础、代码实现和性能对比。
keywords: [LoRA, PEFT, 微调, 参数高效, 低秩分解]
category: 参数高效微调

# AI专用字段
ai_domain: [微调技术]               # AI领域标签
model_types: [LLM, Transformer]     # 适用模型类型
frameworks: [PyTorch, PEFT]         # 相关框架
techniques: [LoRA, 低秩分解]        # 技术标签
difficulty: 中级                    # 难度等级
prerequisites: [PyTorch基础, Transformers库]  # 前置知识
related_tasks: [微调, 迁移学习]     # 相关任务
---
```

## 字段详解

### 1. name（文档标题）

**格式**: 字符串，不超过50字

**生成规则**:
1. 优先使用文档一级标题（`# 标题`）
2. 如果没有标题，从文件名生成
3. 清理Markdown格式（链接、HTML标签等）

**示例**:
```yaml
# ✅ 好的标题
name: BERT模型完整使用指南
name: 如何用LoRA微调大语言模型
name: PyTorch分布式训练最佳实践

# ❌ 不好的标题
name: 这是一个关于BERT模型的详细介绍文档（过长）
name: 使用说明（过于笼统）
name: <div>BERT指南</div>（包含HTML）
```

### 2. description（文档描述）

**格式**: 字符串，100-200字

**生成规则**:
1. 提取文档前50行的非空非标题段落
2. 拼接成连贯的描述
3. 限制在200字以内

**示例**:
```yaml
# ✅ 好的描述
description: 介绍基于JWT的用户认证系统架构设计，包括登录流程、token刷新机制、安全考量等，帮助开发者理解如何构建安全的认证系统。

# ❌ 不好的描述
description: 这是一个文档。（过短）
description: 第一章介绍了...第二章介绍了...第三章...（过于机械）
```

### 3. keywords（关键词）

**格式**: 数组，3-5个关键词

**生成规则**:
1. 从文件名提取英文单词
2. 从内容提取技术关键词
3. 限制在5个以内

**示例**:
```yaml
# ✅ 好的关键词
keywords: [bert, fine-tuning, nlp, transformers, 预训练]

# ❌ 不好的关键词
keywords: [文档, 介绍, 说明]（过于通用）
keywords: [a, the, is]（无意义词）
```

### 4. category（分类）

**格式**: 字符串，分类名称

**生成规则**: 见 `dynamic-category.md`

### 5. ai_domain（AI领域）

**格式**: 数组，1-3个领域标签

**可选值**:
- `大语言模型` - GPT、LLaMA、Mistral等
- `视觉模型` - ViT、CLIP、SAM等
- `多模态` - LLaVA、GPT-4V等
- `编码器模型` - BERT、RoBERTa等
- `语音模型` - Whisper、Wav2Vec2等
- `微调技术` - LoRA、PEFT等
- `量化技术` - 量化、压缩等
- `推理部署` - 推理、部署等
- `训练优化` - 训练、优化等
- `框架工具` - PyTorch、TensorFlow等

**生成规则**:
1. 检查内容中的AI关键词
2. 匹配到对应的领域
3. 最多返回3个最相关的领域

**示例**:
```yaml
# 单一领域
ai_domain: [大语言模型]

# 多个领域
ai_domain: [大语言模型, 微调技术]
ai_domain: [视觉模型, 多模态]
```

### 6. model_types（模型类型）

**格式**: 数组，适用的模型类型

**可选值**:
- `LLM` - 大语言模型
- `Transformer` - Transformer架构
- `Encoder` - 编码器模型
- `Decoder` - 解码器模型
- `Encoder-Decoder` - 编码器-解码器模型
- `Multimodal` - 多模态模型
- 具体模型名: `GPT`, `LLaMA`, `BERT`, `ViT`等

**生成规则**:
1. 检查内容中提到的具体模型
2. 推断模型类型
3. 最多返回5个

**示例**:
```yaml
model_types: [LLM, Transformer]
model_types: [GPT, LLM]
model_types: [Encoder, BERT]
```

### 7. frameworks（相关框架）

**格式**: 数组，相关框架和库

**可选值**:
- `PyTorch`
- `TensorFlow`
- `JAX`
- `Transformers`
- `PEFT`
- `Accelerate`
- `DeepSpeed`
- `wandb`
- 其他常见框架

**生成规则**:
1. 检查内容中提到的框架
2. 匹配已知框架列表
3. 最多返回3个

**示例**:
```yaml
frameworks: [PyTorch, Transformers]
frameworks: [PyTorch, PEFT, Accelerate]
```

### 8. techniques（技术标签）

**格式**: 数组，技术方法标签

**可选值**:
- `LoRA`, `QLoRA`, `AdaLoRA`
- `PEFT`
- `量化`, `8-bit`, `4-bit`, `GPTQ`, `AWQ`
- `微调`, `Fine-tuning`
- `推理`, `Inference`
- `部署`, `Deployment`
- `预训练`, `Pre-training`
- `RLHF`
- 其他技术

**生成规则**:
1. 检查内容中的技术关键词
2. 匹配已知技术
3. 最多返回3个

**示例**:
```yaml
techniques: [LoRA, 低秩分解]
techniques: [量化, 8-bit, GPTQ]
techniques: [微调, RLHF]
```

### 9. difficulty（难度等级）

**格式**: 字符串，单一值

**可选值**:
- `初级` - 入门级内容，适合新手
- `中级` - 需要一定基础
- `高级` - 需要深入理解和经验

**生成规则**:
```python
# 检查高级关键词
advanced_keywords = ['深入', '精通', '专家', 'advanced', 'expert',
                   'deep dive', 'comprehensive', '原理', '实现细节']
if any(kw in content for kw in advanced_keywords):
    return '高级'

# 检查初级关键词
beginner_keywords = ['入门', '初学者', 'beginner', 'getting started',
                   'quickstart', '基础', 'basic', '简介', 'introduction']
if any(kw in content for kw in beginner_keywords):
    return '初级'

# 默认中级
return '中级'
```

**示例**:
```yaml
difficulty: 初级  # "快速开始"类文档
difficulty: 中级  # 一般教程
difficulty: 高级  # "深入理解"类文档
```

### 10. prerequisites（前置知识）

**格式**: 数组，前置知识列表

**常见值**:
- `Python编程`
- `PyTorch基础`
- `TensorFlow基础`
- `Transformers库`
- `深度学习基础`
- `机器学习基础`
- `NLP基础`
- `计算机视觉基础`
- 其他特定知识

**生成规则**:
1. 检查内容中提到的前置要求
2. 匹配常见知识列表
3. 最多返回5个

**示例**:
```yaml
prerequisites: [PyTorch基础, Transformers库]
prerequisites: [Python编程, 深度学习基础, NLP基础]
```

### 11. related_tasks（相关任务）

**格式**: 数组，相关应用任务

**常见值**:
- `文本分类`
- `命名实体识别`
- `问答系统`
- `文本摘要`
- `机器翻译`
- `图像分类`
- `目标检测`
- `语义分割`
- `语音识别`
- `文本生成`
- `对话系统`
- 其他任务

**生成规则**:
1. 检查内容中提到的应用场景
2. 匹配常见任务
3. 最多返回5个

**示例**:
```yaml
related_tasks: [文本分类, 命名实体识别]
related_tasks: [文本生成, 对话系统]
```

## 元数据生成示例

### 示例1: LoRA教程

**输入文档**:
```markdown
# LoRA参数高效微调完整教程

本教程介绍如何使用LoRA技术微调大语言模型...

## 前置要求
- PyTorch基础
- 了解Transformers库

## 快速开始
...
```

**生成元数据**:
```yaml
---
name: LoRA参数高效微调完整教程
description: 本教程介绍如何使用LoRA技术微调大语言模型，包括环境配置、参数设置、训练流程和效果评估。
keywords: [lora, peft, 微调, 参数高效, 教程]
category: 参数高效微调
ai_domain: [微调技术, 大语言模型]
model_types: [LLM, Transformer]
frameworks: [PyTorch, PEFT]
techniques: [LoRA, 微调]
difficulty: 中级
prerequisites: [PyTorch基础, Transformers库]
related_tasks: [微调, 文本生成]
---
```

### 示例2: BERT入门指南

**输入文档**:
```markdown
# BERT模型快速入门

适合初学者的BERT模型入门教程...

## 什么是BERT？
...
```

**生成元数据**:
```yaml
---
name: BERT模型快速入门
description: 适合初学者的BERT模型入门教程，介绍BERT的基本原理、模型结构和使用方法。
keywords: [bert, 入门, 教程, 预训练, nlp]
category: 编码器模型
ai_domain: [编码器模型]
model_types: [Encoder, BERT]
frameworks: [Transformers]
techniques: [预训练]
difficulty: 初级
prerequisites: [Python编程, 深度学习基础]
related_tasks: [文本分类, 问答系统]
---
```

### 示例3: 量化部署高级指南

**输入文档**:
```markdown
# 大模型量化部署深入指南

深入探讨大语言模型的量化技术和部署策略...

## 高级优化技术
...
```

**生成元数据**:
```yaml
---
name: 大模型量化部署深入指南
description: 深入探讨大语言模型的量化技术和部署策略，包括各种量化方法的原理对比、性能分析和生产环境最佳实践。
keywords: [量化, 部署, 优化, 8bit, 4bit, gptq]
category: 量化技术
ai_domain: [量化技术, 推理部署]
model_types: [LLM]
frameworks: [PyTorch, Transformers]
techniques: [量化, 部署, GPTQ]
difficulty: 高级
prerequisites: [PyTorch基础, Transformers库, 模型部署经验]
related_tasks: [推理, 部署]
---
```

## 元数据质量标准

### ✅ 好的元数据

1. **name**: 简洁、明确、不超过50字
2. **description**: 完整、准确、100-200字
3. **keywords**: 具体、相关、3-5个
4. **ai_domain**: 准确反映文档领域
5. **difficulty**: 与内容难度匹配
6. **prerequisites**: 合理的前置要求
7. **related_tasks**: 相关的应用场景

### ❌ 不好的元数据

1. **name**: 过长、模糊、包含格式字符
2. **description**: 过短、过于机械、不准确
3. **keywords**: 过于通用、无意义词
4. **ai_domain**: 与内容不匹配
5. **difficulty**: 与实际难度不符
6. **prerequisites**: 过多或过少
7. **related_tasks**: 不相关的任务

## 元数据使用场景

### 1. 文档检索
通过keywords、ai_domain、techniques等字段进行精确检索。

### 2. 分类组织
通过category字段自动组织文档到对应目录。

### 3. 难度推荐
根据difficulty和prerequisites为用户推荐合适的学习路径。

### 4. 关联推荐
通过related_tasks和model_types推荐相关文档。

### 5. 过滤筛选
根据frameworks、techniques等字段过滤文档。

## 元数据维护

### 自动更新
当文档内容变化时，重新生成元数据：
```bash
python scripts/ai_metadata_generator.py doc.md
```

### 手动调整
可以手动编辑元数据，但建议保持格式一致。

### 批量更新
```bash
# 重新生成所有文档的元数据
for file in knowledge-base/**/*.md; do
    python scripts/ai_metadata_generator.py "$file"
done
```
