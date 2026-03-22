# AI知识库管理工具

一个强大的文档知识管理系统，专为AI知识组织、检索和问答而设计。

## ✨ 核心特性

### 🔄 动态分类体系
- **自适应扩展** - 随知识增长自动创建新分类
- **智能合并** - 检测并合并相似度过高的分类
- **层级演进** - 文档多时自动建议细分子分类
- **语义驱动** - 基于内容而非固定规则分类

### 🤖 AI专用功能
- **智能元数据** - 自动生成AI领域专用元数据字段
- **领域识别** - 识别LLM、视觉、语音、多模态等AI领域
- **技术标签** - 自动提取LoRA、量化、微调等技术标签
- **难度评估** - 自动判断文档难度等级（初级/中级/高级）

### 🔍 智能检索
- **意图识别** - 自动识别概念理解/实践操作/技术选型/问题排查
- **关键词扩展** - 同义词、层级词、关联词自动扩展
- **动态优先级** - 基于当前分类动态调整检索策略
- **相关度评分** - 多因素综合评分

### 📊 演进追踪
- **历史记录** - 完整记录分类创建、合并、细分事件
- **可视化分析** - 生成时间线和网络关系图
- **统计报告** - 提供分类分布和演进统计

## 🚀 快速开始

### 1. 初始化知识库

```bash
# 批量处理现有文档
python scripts/batch_process.py ./docs ./knowledge-base

# 查看初始分类统计
python scripts/knowledge_manager.py ./knowledge-base/_index.json stats
```

### 2. 添加新文档

```bash
# 自动分类和生成AI元数据
python scripts/knowledge_manager.py _index.json add new_document.md

# 工具会：
# 1. 分析文档内容
# 2. 生成AI专用元数据
# 3. 建议分类（可交互调整）
# 4. 保存到对应目录
# 5. 更新索引
```

### 3. 智能检索

```bash
# 检索AI相关问题
python scripts/knowledge_manager.py _index.json search "如何用LoRA微调LLaMA？"

# 或使用独立检索工具
python scripts/smart_retrieval.py _index.json "LoRA微调" --detailed
```

### 4. 优化分类

```bash
# 交互式优化
python scripts/knowledge_manager.py _index.json optimize

# 会检查：
# - 相似分类（建议合并）
# - 大分类（建议细分）
# - 生成优化报告
```

## 📁 目录结构

```
doc-knowledge-manager/
├── SKILL.md                          # Skill主文档
├── README.md                         # 本文件
├── scripts/                          # 工具脚本
│   ├── knowledge_manager.py          # 主管理工具 ⭐
│   ├── batch_process.py              # 批量处理
│   ├── dynamic_category_manager.py   # 动态分类管理
│   ├── ai_metadata_generator.py      # AI元数据生成
│   ├── smart_retrieval.py            # 智能检索
│   └── category_evolution_tracker.py # 演进追踪
└── references/                       # 参考文档
    ├── retrieval-guide.md            # 通用检索指南
    └── ai-retrieval-guide.md         # AI检索详细指南 ⭐
```

## 🛠️ 工具详解

### knowledge_manager.py - 主工具

**最常用的工具**，整合了所有核心功能：

```bash
# 添加文档
python scripts/knowledge_manager.py _index.json add <文档路径>

# 检索
python scripts/knowledge_manager.py _index.json search "查询内容"

# 统计
python scripts/knowledge_manager.py _index.json stats

# 优化
python scripts/knowledge_manager.py _index.json optimize
```

### batch_process.py - 批量处理

适用于初始化大量文档：

```bash
python scripts/batch_process.py <输入目录> <输出目录> --workers 4
```

### smart_retrieval.py - 独立检索

当只需要检索功能时使用：

```bash
python scripts/smart_retrieval.py _index.json "查询" --top-k 10 --output results.json
```

## 💡 使用场景

### 场景1: 建立AI知识库

```bash
# 1. 整理现有文档
python scripts/batch_process.py ./ai-docs ./knowledge-base

# 2. 查看自动生成的分类
python scripts/knowledge_manager.py ./knowledge-base/_index.json stats

# 3. 优化分类体系
python scripts/knowledge_manager.py ./knowledge-base/_index.json optimize

# 4. 开始使用
python scripts/knowledge_manager.py ./knowledge-base/_index.json search "如何微调模型"
```

### 场景2: 日常维护

```bash
# 每天添加新文档
python scripts/knowledge_manager.py _index.json add new-paper.md

# 随时检索
python scripts/knowledge_manager.py _index.json search "最新的量化技术"

# 每周优化
python scripts/knowledge_manager.py _index.json optimize
```

### 场景3: Claude Code中使用

当用户询问AI相关问题时，skill会自动：

1. **识别意图** - 概念理解？实践操作？技术选型？问题排查？
2. **扩展关键词** - "微调" → ["微调", "finetune", "PEFT", "LoRA"]
3. **动态检索** - 基于当前分类优先级检索
4. **生成答案** - 综合多个文档生成结构化答案

## 🎯 AI领域支持

### 支持的AI领域

- **大语言模型 (LLM)**: GPT, LLaMA, Mistral, Qwen, Phi等
- **视觉模型**: ViT, CLIP, BLIP, SAM等
- **多模态**: LLaVA, GPT-4V等
- **编码器**: BERT, RoBERTa, DeBERTa等
- **语音**: Whisper, Wav2Vec2等

### 支持的技术

- **微调技术**: LoRA, QLoRA, AdaLoRA, IA3, Prefix Tuning
- **量化技术**: 8-bit, 4-bit, GPTQ, AWQ, GGUF
- **训练优化**: DeepSpeed, FSDP, Gradient Checkpointing
- **推理部署**: vLLM, TensorRT-LLM, ONNX Runtime

### 生成的AI元数据

```yaml
ai_domain: [微调技术]               # AI领域
model_types: [LLM, Transformer]     # 适用模型
frameworks: [PyTorch, PEFT]         # 相关框架
techniques: [LoRA, 低秩分解]        # 技术标签
difficulty: 中级                    # 难度等级
prerequisites: [PyTorch基础]        # 前置知识
related_tasks: [微调, 迁移学习]     # 相关任务
```

## 📈 分类演进示例

```
阶段1 (初始):
├── 模型文档/
└── 其他/

阶段2 (10个文档):
├── 大语言模型/
├── 参数高效微调/
└── 量化技术/

阶段3 (50个文档):
├── 模型/
│   ├── 大语言模型/
│   │   ├── GPT系列/
│   │   └── LLaMA系列/
│   └── 视觉模型/
├── 技术/
│   ├── 参数高效微调/
│   │   ├── LoRA/
│   │   └── QLoRA/
│   └── 量化技术/
└── 应用/
    ├── NLP任务/
    └── CV任务/
```

## ⚙️ 配置和定制

### 调整分类阈值

在 `dynamic_category_manager.py` 中：

```python
# 分类相似度阈值（默认0.7）
if best_match[1] > 0.7:
    return best_match[0]

# 建议合并的相似度阈值（默认0.85）
if total_similarity >= 0.85:
    similar_pairs.append((cat1, cat2, total_similarity))

# 建议细分的文档数量阈值（默认20）
if len(docs_in_category) < 20:
    return {}
```

### 添加新的AI领域

在 `ai_metadata_generator.py` 中的 `AI_DOMAIN_KEYWORDS` 添加：

```python
AI_DOMAIN_KEYWORDS = {
    # 添加新领域
    'diffusion': ['diffusion', 'stable diffusion', 'ddpm', 'ddim'],
    'mamba': ['mamba', 'state space model', 'ssm'],
    # ...
}
```

## 🔧 故障排除

### 问题1: 分类不准确

**解决方案**:
1. 检查文档是否有足够的AI相关内容
2. 运行优化工具手动调整
3. 添加更多关键词到文档

### 问题2: 检索结果不理想

**解决方案**:
1. 使用更具体的查询词
2. 检查索引是否需要更新
3. 尝试不同的查询表达方式

### 问题3: 批量处理速度慢

**解决方案**:
1. 增加并行worker数量：`--workers 8`
2. 分批处理：`--limit 100`
3. 使用SSD存储

## 📚 更多资源

- **AI检索详细指南**: `references/ai-retrieval-guide.md`
- **通用检索指南**: `references/retrieval-guide.md`
- **Skill主文档**: `SKILL.md`

## 🤝 贡献

欢迎贡献新的：
- AI领域关键词
- 分类规则
- 检索策略
- 工具功能

## 📝 更新日志

### v2.0 (2025-03-21)
- ✨ 新增动态分类体系
- 🤖 新增AI专用元数据生成
- 🔍 新增智能检索功能
- 📊 新增分类演进追踪
- 🛠️ 新增一体化管理工具

### v1.0
- 基础文档处理和分类
- 简单元数据生成
- 基础索引构建

## 📄 许可

本skill为Claude Code生态系统的一部分。

---

**Happy Knowledge Managing! 🎉**

有问题或建议？欢迎在Claude Code中提出issue或PR！