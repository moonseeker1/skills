# AI知识检索指南

本文档介绍如何使用doc-knowledge-manager进行AI相关知识的智能检索和问答。

## 动态分类理念

**核心原则**: AI领域发展迅速，新的模型、技术、框架不断涌现。因此，我们的分类体系应该是**动态演进**的，而不是固定不变的。

### 分类特点

1. **自适应扩展** - 当新文档无法归入现有分类时，自动创建新分类
2. **智能合并** - 定期检查并合并过于相似的分类
3. **层级演进** - 当某个分类文档过多时，自动建议细分子分类
4. **语义驱动** - 基于文档内容而非固定规则进行分类

### 示例：分类演进过程

```
阶段1（初始）:
├── 模型文档/
├── 训练优化/
└── 其他/

阶段2（10个文档后）:
├── 大语言模型/        # 从"模型文档"中细分
├── 视觉模型/          # 从"模型文档"中细分
├── 训练优化/
├── 参数高效微调/      # 新增分类
└── 量化技术/          # 新增分类

阶段3（50个文档后）:
├── 模型/
│   ├── 大语言模型/
│   │   ├── GPT系列/
│   │   └── LLaMA系列/
│   ├── 视觉模型/
│   └── 多模态模型/    # 新增分类
├── 技术/
│   ├── 训练优化/
│   ├── 参数高效微调/
│   │   ├── LoRA/
│   │   └── QLoRA/
│   └── 量化技术/
└── 应用/
    ├── NLP任务/
    └── CV任务/        # 新增分类
```

## AI检索特点

与通用文档检索相比，AI知识检索有以下特点：

1. **概念关联性强** - AI概念之间存在复杂的依赖和关联关系
2. **技术更新快** - 需要快速定位最新的技术文档
3. **实践导向** - 用户通常需要代码示例和操作指南
4. **多层次需求** - 从概念理解到实践操作到性能优化
5. **分类动态性** - 分类体系会随着知识增长而演进

## 检索策略

### 1. 问题意图识别

首先识别用户问题的意图类型：

#### 概念理解型
**特征**: "什么是..."、"...的原理"、"...和...的区别"
**策略**: 检索概念解释、原理说明、对比分析类文档

**示例**:
```
用户: "什么是LoRA？"

识别: 概念理解型
检索:
  - LoRA参数高效微调技术详解（核心概念）
  - PEFT技术概览（背景知识）
  - LoRA vs AdaLoRA vs QLoRA对比（扩展理解）

答案结构:
  1. 简洁定义（1-2句）
  2. 核心原理（配图/公式）
  3. 应用场景
  4. 相关技术对比
  5. 延伸阅读链接
```

#### 实践操作型
**特征**: "如何..."、"...教程"、"...步骤"
**策略**: 检索快速开始、教程、代码示例类文档

**示例**:
```
用户: "如何使用LoRA微调LLaMA模型？"

识别: 实践操作型
检索:
  - LoRA快速开始指南（步骤教程）
  - LLaMA模型微调实战（具体案例）
  - LoRA参数配置最佳实践（调优指南）
  - LoRA常见问题排查（故障处理）

答案结构:
  1. 环境准备（依赖安装）
  2. 快速开始代码
  3. 参数配置说明
  4. 训练流程
  5. 效果评估
  6. 常见问题
```

#### 技术选型型
**特征**: "选哪个..."、"...对比"、"...优缺点"
**策略**: 检索性能对比、基准测试、最佳实践类文档

**示例**:
```
用户: "应该用LoRA还是QLoRA？"

识别: 技术选型型
检索:
  - LoRA vs QLoRA性能对比（直接对比）
  - 量化技术选型指南（选型建议）
  - LoRA和QLoRA适用场景（场景分析）

答案结构:
  1. 快速对比表（关键指标）
  2. 详细对比（显存、速度、效果）
  3. 选型建议（基于场景）
  4. 实测数据（如果有）
  5. 推荐方案
```

#### 问题排查型
**特征**: "报错..."、"...不工作"、"...怎么办"
**策略**: 检索故障排查、常见问题、性能优化类文档

**示例**:
```
用户: "LoRA训练时显存不足怎么办？"

识别: 问题排查型
检索:
  - LoRA常见问题排查（问题集合）
  - 显存优化技巧（优化方法）
  - QLoRA量化微调（替代方案）
  - Gradient Checkpointing使用（优化技术）

答案结构:
  1. 问题诊断（可能原因）
  2. 立即可用的解决方案
  3. 进阶优化方法
  4. 替代方案
  5. 预防措施
```

### 2. 关键词扩展

AI领域术语多样，需要扩展关键词以提高召回率：

#### 同义词扩展
```
"微调" → ["微调", "fine-tune", "finetune", "fine tuning"]
"量化" → ["量化", "quantiz", "quantization", "8bit", "4bit"]
"推理" → ["推理", "inference", "预测", "prediction"]
"编码器" → ["编码器", "encoder", "encoding"]
```

#### 上下位词扩展
```
"LLM" → ["LLM", "大语言模型", "GPT", "LLaMA", "BLOOM", ...]
"PEFT" → ["PEFT", "LoRA", "AdaLoRA", "QLoRA", "Prefix Tuning", ...]
"量化" → ["量化", "8-bit", "4-bit", "GPTQ", "AWQ", "bnb", ...]
```

#### 关联词扩展
```
"LoRA" → ["LoRA", "PEFT", "微调", "低秩分解", "秩", "alpha"]
"BERT" → ["BERT", "预训练", "MLM", "NSP", "encoder", "transformer"]
```

### 3. 分类优先级（动态调整）

**重要**: 以下优先级表是基于当前知识库的示例。实际检索时应：
1. 首先检查 `_index.json` 中的实际分类
2. 根据当前分类结构动态调整优先级
3. 如果发现新分类，更新检索策略

#### 当前分类优先级示例

| 问题主题 | 优先检索分类 | 次要分类 |
|---------|------------|---------|
| 模型选择 | 大语言模型、视觉模型等模型相关分类 | 训练优化、应用任务 |
| 微调训练 | 参数高效微调、训练优化 | 相关模型分类、框架工具 |
| 推理部署 | 推理部署 | 量化技术、框架工具 |
| 性能优化 | 量化技术、训练优化 | 推理部署 |
| 代码实现 | 框架工具 | 相关应用任务分类 |

#### 动态优先级判断

```python
def determine_category_priority(query, current_categories):
    """
    根据查询和当前分类动态确定优先级
    """
    # 1. 分析查询主题
    themes = analyze_query_themes(query)

    # 2. 在当前分类中查找匹配
    priority = []
    for theme in themes:
        matching_cats = find_matching_categories(theme, current_categories)
        priority.extend(matching_cats)

    # 3. 返回优先级列表（按匹配度排序）
    return sort_by_relevance(priority)
```

**示例**:
```
知识库当前分类: [大语言模型, 视觉模型, 参数高效微调, 量化技术, NLP任务, CV任务]

用户查询: "如何用LoRA微调LLaMA？"
→ 动态识别主题: ["微调", "LLaMA"]
→ 匹配分类: ["参数高效微调", "大语言模型"]
→ 优先级: ["参数高效微调", "大语言模型", "量化技术", ...]
```

### 4. 多文档融合

当问题需要综合多个文档时：

#### 横向对比
```
用户: "BERT、RoBERTa和DeBERTa哪个好？"

需要的文档:
  1. BERT模型文档 - 了解BERT特点
  2. RoBERTa模型文档 - 了解RoBERTa改进
  3. DeBERTa模型文档 - 了解DeBERTa创新
  4. 编码器模型对比 - 综合对比分析

融合策略:
  - 从各模型文档提取关键特性
  - 从对比文档获取性能数据
  - 整理成对比表格
  - 给出场景化建议
```

#### 纵向深入
```
用户: "从零开始训练一个文本分类模型"

需要的文档:
  1. 数据预处理 - 数据加载和预处理
  2. 模型选择 - 选择合适的预训练模型
  3. 微调指南 - 微调步骤和参数
  4. 评估方法 - 模型评估指标
  5. 部署方案 - 模型部署

融合策略:
  - 按流程顺序组织
  - 每个步骤引用对应文档
  - 提供完整代码示例
  - 链接到详细文档章节
```

## 检索流程

### 标准检索流程

```
1. 问题分析
   ↓
2. 意图识别（概念/实践/选型/排查）
   ↓
3. 关键词提取与扩展
   ↓
4. 确定分类优先级
   ↓
5. Level 1: 分类检索
   ↓
6. Level 2: 文档筛选
   ↓
7. Level 3: 内容提取
   ↓
8. 答案生成
   ↓
9. 相关资源推荐
```

### 快速检索流程（简单问题）

```
1. 关键词匹配
   ↓
2. 直接定位文档
   ↓
3. 提取答案
```

## 答案生成模板

### 概念解释模板

```markdown
## [概念名称]

**一句话定义**: [简洁定义]

### 核心原理
[原理解释，必要时配图/公式]

### 关键特性
- 特性1: 说明
- 特性2: 说明
- 特性3: 说明

### 应用场景
- 场景1: 说明
- 场景2: 说明

### 与相关技术对比
| 技术 | 特点 | 适用场景 |
|-----|------|---------|
| 本技术 | ... | ... |
| 技术2 | ... | ... |

### 代码示例
```python
# 简洁的示例代码
```

### 深入学习
- 📄 [详细文档](链接) - 深入理解原理
- 📄 [实践指南](链接) - 动手实践
- 📄 [最佳实践](链接) - 进阶优化
```

### 实践操作模板

```markdown
## [操作任务]

### 前置要求
- 环境: Python 3.8+, PyTorch 2.0+
- 依赖: `pip install transformers peft`
- 知识: [需要的前置知识]

### 快速开始

**1. 环境准备**
```python
# 安装依赖
pip install transformers peft accelerate
```

**2. 基础用法**
```python
# 完整可运行的代码示例
```

**3. 参数配置**
| 参数 | 默认值 | 说明 |
|-----|-------|------|
| param1 | value1 | 说明 |

### 详细步骤
1. **步骤1**: 说明
2. **步骤2**: 说明

### 常见问题
**Q: 问题描述**
A: 解决方案

### 进阶优化
- 优化1: 说明
- 优化2: 说明

### 完整示例
- 📄 [完整代码](链接)
- 📄 [Colab笔记本](链接)
```

### 问题排查模板

```markdown
## [问题描述]

### 快速诊断

**症状**: [问题表现]
**可能原因**:
1. 原因1
2. 原因2

### 解决方案

#### 方案1: [方案名称]（推荐）
```python
# 解决代码
```
**适用场景**: ...
**优点**: ...
**缺点**: ...

#### 方案2: [方案名称]
...

### 预防措施
- 建议1
- 建议2

### 相关资源
- 📄 [详细排查指南](链接)
- 📄 [性能优化技巧](链接)
```

## 实战案例

### 案例1: 概念理解

**用户问题**: "什么是LoRA微调？和全量微调有什么区别？"

**检索过程**:
1. 识别意图: 概念理解 + 技术对比
2. 关键词: ["LoRA", "微调", "fine-tune", "全量微调", "full fine-tuning"]
3. 分类优先级: 训练优化 > PEFT
4. 检索文档:
   - LoRA参数高效微调技术详解 ✓
   - 全量微调 vs 参数高效微调对比 ✓
   - PEFT技术概览 ✓

**生成的答案**:
```markdown
## LoRA微调技术

**一句话定义**: LoRA (Low-Rank Adaptation) 是一种参数高效的微调方法，通过低秩分解大幅减少需要训练的参数量。

### 核心原理
LoRA冻结预训练模型的权重，在Transformer的每一层注入可训练的秩分解矩阵。假设权重更新ΔW可以分解为两个低秩矩阵的乘积：ΔW = B × A，其中B ∈ R^(d×r)，A ∈ R^(r×k)，秩r << min(d, k)。

### 与全量微调的对比

| 特性 | LoRA微调 | 全量微调 |
|-----|---------|---------|
| 可训练参数 | ~0.1% | 100% |
| 显存需求 | 低 (可量化) | 高 |
| 训练速度 | 快 | 慢 |
| 模型效果 | 接近全量 | 最优 |
| 模型存储 | 极小 (几MB) | 大 (几GB) |

### 代码示例
```python
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM

# 加载基础模型
model = AutoModelForCausalLM.from_pretrained("meta-llama/Llama-2-7b")

# 配置LoRA
lora_config = LoraConfig(
    r=8,  # 秩
    lora_alpha=32,
    target_modules=["q_proj", "v_proj"],
    lora_dropout=0.1,
)

# 应用LoRA
model = get_peft_model(model, lora_config)
model.print_trainable_parameters()
# 输出: trainable params: 4,194,304 || all params: 6,742,609,920 || trainable%: 0.06%
```

### 什么时候用LoRA？
✅ 显存有限 (单卡或少量GPU)
✅ 需要快速实验多个任务
✅ 需要存储多个微调版本
✅ 模型部署资源受限

### 什么时候用全量微调？
✅ 追求最佳性能
✅ 数据充足且高质量
✅ 计算资源丰富
✅ 任务与预训练差异大

### 深入学习
- 📄 [LoRA详细原理](训练优化/lora详解.md) - 数学推导和原理解析
- 📄 [LoRA实战指南](训练优化/lora实战.md) - 完整训练流程
- 📄 [LoRA参数调优](训练优化/lora调参.md) - 参数选择和优化技巧
```

### 案例2: 实践操作

**用户问题**: "如何用4-bit量化加载LLaMA-2-70B并在单张A100上推理？"

**检索过程**:
1. 识别意图: 实践操作 + 量化技术
2. 关键词: ["4-bit", "量化", "quantiz", "LLaMA-2", "70B", "A100", "推理", "inference", "bnb", "bitsandbytes"]
3. 分类优先级: 量化技术 > 推理部署 > 大语言模型
4. 检索文档:
   - 4-bit量化加载大模型指南 ✓
   - bitsandbytes使用教程 ✓
   - LLaMA-2模型使用说明 ✓
   - 大模型推理内存优化 ✓

**生成的答案**:
```markdown
## 4-bit量化加载LLaMA-2-70B

### 前置要求
- GPU: NVIDIA A100 80GB (推荐) 或 A100 40GB (勉强可行)
- 环境: Python 3.8+, PyTorch 2.0+, CUDA 11.8+
- 依赖库: transformers, accelerate, bitsandbytes

### 环境准备

```bash
# 安装依赖
pip install transformers accelerate bitsandbytes

# 登录Hugging Face (LLaMA-2需要授权)
huggingface-cli login
```

### 快速开始

**基础加载方式**
```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "meta-llama/Llama-2-70b-hf"

# 4-bit量化加载
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    load_in_4bit=True,              # 启用4-bit量化
    bnb_4bit_compute_dtype=torch.float16,  # 计算精度
    bnb_4bit_use_double_quant=True,  # 使用双重量化节省更多显存
    bnb_4bit_quant_type="nf4",       # NF4量化类型
    device_map="auto"                # 自动分配设备
)

tokenizer = AutoTokenizer.from_pretrained(model_id)

# 推理
prompt = "Explain quantum computing in simple terms."
inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
outputs = model.generate(**inputs, max_new_tokens=100)
print(tokenizer.decode(outputs[0], skip_special_tokens=True))
```

### 显存占用分析

| 加载方式 | 显存占用 (70B模型) |
|---------|-----------------|
| FP16 (全精度) | ~140GB ❌ |
| 8-bit量化 | ~70GB ⚠️ |
| 4-bit量化 (单量化) | ~40GB ✅ |
| 4-bit量化 (双重量化) | ~35GB ✅✅ |

**A100 80GB**: 完全足够，还有空间进行推理
**A100 40GB**: 使用双重量化勉强可行，但推理时可能OOM

### 优化配置

**进一步节省显存**
```python
from transformers import BitsAndBytesConfig

# 更激进的量化配置
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_compute_dtype=torch.float16,
    bnb_4bit_use_double_quant=True,
    bnb_4bit_quant_type="nf4",
)

model = AutoModelForCausalLM.from_pretrained(
    model_id,
    quantization_config=bnb_config,
    device_map="auto",
    torch_dtype=torch.float16,
    low_cpu_mem_usage=True,  # 减少CPU内存占用
)

# 启用gradient checkpointing (如果需要微调)
model.gradient_checkpointing_enable()
```

### 推理优化

**使用Flash Attention 2 (需要Ampere+ GPU)**
```python
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    load_in_4bit=True,
    attn_implementation="flash_attention_2",  # Flash Attention 2
    device_map="auto"
)
```

### 常见问题

**Q: 加载时OOM怎么办？**
A:
1. 确保使用双重量化 (`bnb_4bit_use_double_quant=True`)
2. 使用 `device_map="auto"` 自动分配
3. 减小 `max_new_tokens` 限制
4. 考虑使用offload策略: `device_map="balanced_low_0"`

**Q: 推理速度慢怎么办？**
A:
1. 使用Flash Attention 2加速
2. 启用KV Cache (默认启用)
3. 使用vLLM或TensorRT-LLM等推理引擎

**Q: 量化后效果下降明显？**
A:
1. NF4量化通常效果很好，下降不明显
2. 尝试改用FP4: `bnb_4bit_quant_type="fp4"`
3. 或者使用8-bit量化: `load_in_8bit=True`

### 进阶资源
- 📄 [bitsandbytes完整文档](量化技术/bitsandbytes.md)
- 📄 [量化技术对比](量化技术/量化对比.md)
- 📄 [大模型推理优化](推理部署/推理优化.md)
- 🔗 [Hugging Face量化文档](https://huggingface.co/docs/transformers/main_classes/quantization)
```

## 检索效果评估

### 评估指标

1. **准确率**: 检索到的文档是否与问题相关
2. **召回率**: 是否检索到所有相关文档
3. **答案质量**: 生成的答案是否完整、准确、有用
4. **用户满意度**: 用户反馈和后续问题

### 持续优化

根据用户反馈持续优化检索策略：
- 记录未能很好回答的问题
- 分析哪些文档被频繁一起检索
- 优化关键词扩展规则
- 改进答案生成模板
