name: doc-knowledge-manager
description: |
  AI知识库管理工具，用于组织和检索AI知识文档，支持动态分类和智能检索。

  核心能力：
  1. 动态分类体系 - 随知识增长自动演进
  2. AI智能元数据 - 自动识别模型、技术、框架
  3. 语义检索 - 意图识别+关键词扩展

  触发场景：
  - 用户需要组织或管理AI知识文档
  - 用户询问AI、机器学习、深度学习技术问题
  - 用户需要构建或维护AI知识库
  - 用户提到文档分类、元数据生成、知识检索

  当涉及AI、ML、DL、模型训练/部署、PyTorch、TensorFlow、BERT、GPT等问题时，优先使用此skill进行知识检索。

compatibility:
  - 文件系统读写权限
  - Python 3.6+环境
  - 可选：matplotlib、networkx、pandas（用于可视化）

---

# 文档知识管理器

AI知识库管理工具，支持动态分类、智能元数据生成和语义检索。

## 快速开始

### 场景1: 初始化知识库
```bash
# 批量处理文档
python scripts/knowledge_manager.py _index.json add <文档路径>
```
📖 详细使用说明见：`references/tools-guide.md`

### 场景2: 智能检索
```bash
# 自动触发或手动使用
python scripts/knowledge_manager.py _index.json search "查询内容"
```
📖 检索策略见：`references/ai-retrieval-guide.md`

### 场景3: 优化分类
```bash
# 定期运行
python scripts/knowledge_manager.py _index.json optimize
```

## 核心工作流程

### 1. 添加新文档

当用户添加AI相关文档时：

**Step 1: 读取文档**
- 使用 Read 工具读取文档内容

**Step 2: 生成AI元数据**
```yaml
---
name: 文档标题
description: 文档描述
keywords: [关键词]
category: 分类名称
ai_domain: [AI领域]           # 新增
model_types: [模型类型]       # 新增
frameworks: [框架]            # 新增
techniques: [技术]            # 新增
difficulty: 难度              # 新增
prerequisites: [前置知识]     # 新增
related_tasks: [相关任务]     # 新增
---
```
📖 元数据格式详见：`references/metadata-format.md`

**Step 3: 动态分类**
- 分析文档内容
- 匹配现有分类（相似度 > 0.7）
- 低置信度时创建新分类
- 保存到对应目录

📖 分类机制详见：`references/dynamic-category.md`

**Step 4: 更新索引**
- 更新 `_index.json`
- 记录演进历史

### 2. 检索知识

当用户提出AI相关问题时：

**Step 1: 识别问题意图**
```
"什么是LoRA？" → 概念理解型
"如何微调LLaMA？" → 实践操作型
"BERT vs RoBERTa？" → 技术选型型
"显存不足怎么办？" → 问题排查型
```

**Step 2: 扩展关键词**
```
"微调" → ["微调", "finetune", "PEFT", "LoRA"]
"量化" → ["量化", "quantization", "8bit", "4bit"]
```

**Step 3: 动态确定分类优先级**
```python
# 基于当前知识库的实际分类动态调整
query: "如何用LoRA微调LLaMA？"
→ 识别主题: ["微调", "LLaMA"]
→ 匹配分类: ["参数高效微调", "大语言模型"]
→ 优先级: ["参数高效微调", "大语言模型", ...]
```

**Step 4: 检索文档**
- 在优先分类中检索
- 计算相关度得分
- 返回top-k结果

**Step 5: 生成答案**
- 基于检索到的文档
- 根据问题意图调整答案结构
- 提供相关文档链接

📖 详细检索策略见：`references/ai-retrieval-guide.md`

### 3. 优化分类体系

定期运行优化工具：

**检查1: 相似分类合并**
```
发现: "大语言模型" <-> "LLM文档" (相似度 85.5%)
操作: 询问用户是否合并
```

**检查2: 大分类细分**
```
发现: "参数高效微调" (30个文档)
建议: 创建子分类
  - 参数高效微调/LoRA (15个文档)
  - 参数高效微调/QLoRA (10个文档)
```

**检查3: 生成优化报告**
- 分类统计
- 演进历史
- 优化建议

## 可用工具

### 主工具 - knowledge_manager.py
一体化管理工具，支持4个命令：
- `add` - 添加文档（自动分类+生成AI元数据）
- `search` - 智能检索
- `stats` - 查看统计
- `optimize` - 优化分类体系

### 其他工具
- `batch_process.py` - 批量处理大量文档
- `smart_retrieval.py` - 独立检索工具
- `ai_metadata_generator.py` - 单文档元数据生成
- `dynamic_category_manager.py` - 分类管理
- `category_evolution_tracker.py` - 演进追踪

📖 所有工具的详细使用说明见：`references/tools-guide.md`

## 动态分类体系

**核心原则**: 分类随知识增长而演进

### 三大特性
1. **自适应扩展** - 自动创建新分类
2. **智能合并** - 检测并合并相似分类
3. **层级演进** - 自动建议细分子分类

### 演进示例
```
阶段1 (10个文档):
├── 大语言模型/
├── 训练优化/
└── 其他/

阶段2 (30个文档):
├── 大语言模型/
├── 参数高效微调/  # 新增
├── 量化技术/      # 新增
└── 训练优化/

阶段3 (60个文档):
├── 模型/
│   ├── 大语言模型/
│   │   ├── GPT系列/
│   │   └── LLaMA系列/
│   └── 视觉模型/
└── 技术/
    ├── 参数高效微调/
    │   ├── LoRA/
    │   └── QLoRA/
    └── 量化技术/
```

📖 分类详细说明见：`references/dynamic-category.md`

## AI专用元数据

为AI文档自动生成专用字段：

### 元数据示例
```yaml
---
name: LoRA参数高效微调技术详解
description: 深入介绍LoRA技术的原理、实现和应用场景
keywords: [LoRA, PEFT, 微调, 参数高效]
category: 参数高效微调
ai_domain: [微调技术]               # AI领域
model_types: [LLM, Transformer]     # 适用模型
frameworks: [PyTorch, PEFT]         # 相关框架
techniques: [LoRA, 低秩分解]        # 技术标签
difficulty: 中级                    # 难度等级
prerequisites: [PyTorch基础]        # 前置知识
related_tasks: [微调, 迁移学习]     # 相关任务
---
```

### 生成规则
- `ai_domain`: 检测内容中的AI关键词（LLM、视觉、语音等）
- `model_types`: 提取提到的模型（GPT、BERT等）
- `frameworks`: 匹配已知框架（PyTorch、TensorFlow等）
- `techniques`: 识别技术标签（LoRA、量化等）
- `difficulty`: 基于关键词判断（"入门"→初级，"深入"→高级）
- `prerequisites`: 提取前置要求
- `related_tasks`: 识别应用场景

📖 完整格式规范见：`references/metadata-format.md`

## 智能检索功能

### 意图识别
```
"什么是..." → 概念理解型 → 返回原理、对比、应用
"如何..." → 实践操作型 → 返回教程、代码、配置
"选哪个..." → 技术选型型 → 返回对比、基准测试、建议
"报错..." → 问题排查型 → 返回故障排查、解决方案
```

### 关键词扩展
- **同义词**: "微调" → ["微调", "finetune", "fine-tune"]
- **层级词**: "LLM" → ["LLM", "大语言模型", "GPT", "LLaMA"]
- **关联词**: "LoRA" → ["LoRA", "PEFT", "微调", "低秩分解"]

### 动态优先级
基于当前知识库的实际分类动态调整检索优先级，而不是使用固定的优先级表。

📖 详细检索策略见：`references/ai-retrieval-guide.md`

## 索引结构

`_index.json` 包含：

```json
{
  "version": "2.0",
  "generated_at": "2024-01-15T10:00:00Z",
  "root_path": "/path/to/knowledge-base",
  "total_documents": 47,
  "categories": {
    "大语言模型": {
      "count": 16,
      "description": "涵盖GPT、LLaMA、Mistral等大语言模型",
      "keywords": ["gpt", "llama", "mistral", ...],
      "path": "大语言模型/"
    }
  },
  "documents": [
    {
      "name": "LoRA参数高效微调",
      "description": "介绍PEFT技术，包括LoRA、IA3等方法",
      "keywords": ["peft", "lora", "微调"],
      "category": "参数高效微调",
      "path": "参数高效微调/lora.md",
      "ai_domain": ["微调技术"],
      "difficulty": "中级"
    }
  ]
}
```

## 何时读取References

**references/tools-guide.md** - 当需要：
- 了解工具的详细参数和选项
- 查看完整的使用示例
- 故障排除

**references/metadata-format.md** - 当需要：
- 了解元数据字段的详细含义
- 查看元数据生成规则
- 了解元数据质量标准

**references/dynamic-category.md** - 当需要：
- 理解分类决策机制
- 查看分类优化策略
- 了解分类演进历史

**references/ai-retrieval-guide.md** - 当需要：
- 深入理解检索策略
- 查看意图识别规则
- 了解多文档融合方法

**references/retrieval-guide.md** - 当需要：
- 了解通用文档检索（非AI专用）
- 查看渐进式披露原则

## 典型使用场景

### 场景1: 初始化知识库
```bash
# 1. 批量处理
python scripts/batch_process.py ./docs ./knowledge-base

# 2. 查看统计
python scripts/knowledge_manager.py ./knowledge-base/_index.json stats

# 3. 优化分类
python scripts/knowledge_manager.py ./knowledge-base/_index.json optimize
```

### 场景2: 回答AI技术问题
用户: "如何用LoRA微调LLaMA模型？"

自动执行：
1. 识别意图 → 实践操作型
2. 扩展关键词 → ["LoRA", "微调", "LLaMA", "finetune", "PEFT"]
3. 检索文档 → 找到5个相关文档
4. 生成答案 → 基于文档内容生成结构化答案
5. 提供链接 → 推荐相关文档

### 场景3: 维护知识库
```bash
# 每周运行
python scripts/knowledge_manager.py _index.json optimize

# 查看演进
python scripts/category_evolution_tracker.py _index.json --summary
```

## 最佳实践

1. **渐进式导入** - 先导入少量文档测试，确认效果后再批量处理
2. **定期优化** - 每周运行一次优化命令
3. **人工审核** - 关键文档添加后人工检查分类
4. **保留历史** - 不要删除演进历史文件
5. **关键词质量** - 为重要文档手动优化关键词

## 注意事项

1. **备份重要** - 批量处理前备份原始文档
2. **分类平衡** - 单个分类不应超过总文档数的30%
3. **元数据完整** - 确保AI文档都有完整的元数据
4. **索引更新** - 添加/修改文档后记得更新索引

## 获取帮助

所有工具都支持 `--help` 参数：
```bash
python scripts/knowledge_manager.py --help
python scripts/batch_process.py --help
python scripts/smart_retrieval.py --help
```
