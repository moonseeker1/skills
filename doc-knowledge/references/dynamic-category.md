# 动态分类体系详解

本文档详细说明动态分类机制、演进规则和优化策略。

## 核心理念

**传统分类 vs 动态分类**

| 特性 | 传统分类 | 动态分类 |
|------|---------|---------|
| 分类创建 | 预设固定分类 | 基于内容自动创建 |
| 分类数量 | 固定不变 | 随知识增长而增长 |
| 分类调整 | 手动维护 | 自动合并/细分 |
| 适应性 | 差（新领域无法归入） | 强（自动适应新领域） |

**核心原则**:
1. **自适应扩展** - 当新文档无法归入现有分类时，自动创建新分类
2. **智能合并** - 定期检查并合并过于相似的分类
3. **层级演进** - 当某个分类文档过多时，自动建议细分子分类
4. **语义驱动** - 基于文档内容而非固定规则进行分类

## 分类生命周期

### 阶段1: 初始状态（0-10个文档）

```
知识库结构:
├── 模型文档/
├── 训练优化/
└── 其他/
```

**特点**:
- 分类数量少（3-5个）
- 分类比较宽泛
- 大部分文档归入"其他"

**策略**:
- 快速积累文档
- 观察文档分布
- 为下一步细分做准备

### 阶段2: 分类细化（10-50个文档）

```
知识库结构:
├── 大语言模型/        # 从"模型文档"细分
├── 视觉模型/          # 从"模型文档"细分
├── 参数高效微调/      # 新增分类
├── 量化技术/          # 新增分类
├── 训练优化/
└── 其他/
```

**特点**:
- 分类数量增加（5-10个）
- 分类更具体
- "其他"分类减少

**策略**:
- 自动检测相似分类
- 建议合并重复分类
- 开始准备子分类

### 阶段3: 层级演进（50+个文档）

```
知识库结构:
├── 模型/
│   ├── 大语言模型/
│   │   ├── GPT系列/
│   │   └── LLaMA系列/
│   ├── 视觉模型/
│   └── 多模态模型/
├── 技术/
│   ├── 参数高效微调/
│   │   ├── LoRA/
│   │   └── QLoRA/
│   └── 量化技术/
└── 应用/
    ├── NLP任务/
    └── CV任务/
```

**特点**:
- 形成层级结构
- 分类更加精细
- 有明确的组织逻辑

**策略**:
- 定期优化层级结构
- 保持分类平衡
- 避免过度细分

## 分类决策机制

### 1. 分类匹配流程

```python
def classify_document(doc):
    """文档分类决策流程"""

    # Step 1: 提取文档特征
    keywords = extract_keywords(doc)
    themes = extract_themes(doc)
    content = doc.content

    # Step 2: 计算与现有分类的相似度
    similarities = []
    for category in existing_categories:
        similarity = calculate_similarity(
            category, keywords, themes, content
        )
        similarities.append((category, similarity))

    # Step 3: 决策
    best_match = max(similarities, key=lambda x: x[1])

    if best_match[1] > 0.7:
        # 高置信度：直接归入
        return best_match[0]
    elif best_match[1] > 0.5:
        # 中置信度：建议分类
        return suggest_with_review(best_match[0])
    else:
        # 低置信度：创建新分类
        return create_new_category(keywords, themes)
```

### 2. 相似度计算

```python
def calculate_similarity(category, keywords, themes, content):
    """计算文档与分类的相似度"""

    score = 0.0

    # 1. 关键词重叠度（权重：0.5）
    category_keywords = get_category_keywords(category)
    keyword_overlap = len(set(keywords) & set(category_keywords))
    keyword_score = keyword_overlap / max(len(keywords), 1)
    score += keyword_score * 0.5

    # 2. 主题匹配度（权重：0.3）
    theme_match = 1.0 if category in themes else 0.0
    score += theme_match * 0.3

    # 3. 内容相关性（权重：0.2）
    content_match = 1.0 if category.lower() in content.lower() else 0.0
    score += content_match * 0.2

    return score
```

### 3. 新分类创建

```python
def create_new_category(keywords, themes):
    """创建新分类"""

    # 1. 选择最相关的主题作为基础
    if themes:
        base_name = themes[0]
    else:
        # 从关键词推断
        base_name = infer_from_keywords(keywords)

    # 2. 优化分类名称
    category_name = refine_category_name(base_name, keywords)

    # 3. 创建分类
    create_category(
        name=category_name,
        description=f"包含{', '.join(keywords[:3])}相关内容",
        keywords=keywords
    )

    return category_name
```

## 分类优化机制

### 1. 相似分类合并

**触发条件**: 定期运行或手动触发

**检测方法**:
```python
def find_similar_categories(threshold=0.85):
    """查找相似度超过阈值的分类对"""

    categories = get_all_categories()
    similar_pairs = []

    for i, cat1 in enumerate(categories):
        for cat2 in categories[i+1:]:
            # 计算名称相似度
            name_sim = sequence_matcher(cat1.name, cat2.name)

            # 计算关键词相似度
            kw1 = set(cat1.keywords)
            kw2 = set(cat2.keywords)
            keyword_sim = len(kw1 & kw2) / len(kw1 | kw2)

            # 综合相似度
            total_sim = (name_sim + keyword_sim) / 2

            if total_sim >= threshold:
                similar_pairs.append((cat1, cat2, total_sim))

    return similar_pairs
```

**合并流程**:
```
1. 发现相似分类对：("大语言模型", "LLM文档") - 相似度 85.5%
2. 询问用户确认
3. 选择保留的分类名称
4. 合并文档
5. 合并关键词
6. 删除旧分类
7. 更新索引
8. 记录演进历史
```

### 2. 大分类细分

**触发条件**: 某分类下文档数 > 20

**检测方法**:
```python
def suggest_subcategories(category):
    """建议子分类"""

    if category.doc_count < 20:
        return {}

    # 获取该分类下的所有文档
    docs = get_documents_in_category(category)

    # 分析文档，寻找聚类
    subcategories = defaultdict(list)

    for doc in docs:
        # 提取文档的子主题
        sub_themes = extract_sub_themes(doc)

        for theme in sub_themes:
            subcategory_name = f"{category}/{theme}"
            subcategories[subcategory_name].append(doc)

    # 只返回有足够文档的子分类建议
    return {
        subcat: docs
        for subcat, docs in subcategories.items()
        if len(docs) >= 5
    }
```

**细分流程**:
```
1. 检测到"参数高效微调"分类有30个文档
2. 分析文档内容，发现子主题：
   - LoRA相关：15个文档
   - QLoRA相关：10个文档
   - AdaLoRA相关：5个文档
3. 建议创建子分类：
   - 参数高效微调/LoRA
   - 参数高效微调/QLoRA
4. 用户确认
5. 创建子目录
6. 移动文档
7. 更新索引
8. 记录演进历史
```

### 3. 分类平衡检查

**目标**: 保持分类之间的平衡

**检查规则**:
- 单个分类不应超过总文档数的30%
- "其他"分类不应超过总文档数的10%
- 分类数量建议在5-15个之间

**调整策略**:
```
如果某分类过大（>30%）:
  → 建议细分该分类

如果"其他"分类过大（>10%）:
  → 检查是否需要创建新分类
  → 检查是否需要调整现有分类

如果分类数量过多（>15）:
  → 检查是否可以合并相似分类

如果分类数量过少（<5）:
  → 检查是否需要细分大分类
```

## 分类命名规范

### 1. 命名原则

- **使用中文** - 便于中文用户理解
- **简洁明了** - 控制在2-6个字
- **层级清晰** - 如"模型/大语言模型"
- **避免歧义** - 不使用"其他"、"杂项"
- **保持开放** - 能容纳未来的扩展

### 2. 命名模式

#### 顶层分类（一级）
```
✅ 好的命名：
- 大语言模型
- 视觉模型
- 参数高效微调
- 量化技术

❌ 不好的命名：
- 模型（过于宽泛）
- 技术1（无意义编号）
- 其他（无明确含义）
```

#### 子分类（二级）
```
✅ 好的命名：
- 大语言模型/GPT系列
- 大语言模型/LLaMA系列
- 参数高效微调/LoRA

❌ 不好的命名：
- GPT（缺少上下文）
- 技术/子技术1（无意义）
```

### 3. 名称映射

为了统一命名，使用以下映射：

| 检测到的名称 | 统一为 |
|------------|--------|
| 模型架构, 模型设计 | 模型文档 |
| 训练, Training, 优化 | 训练优化 |
| 微调, Fine-tune, PEFT | 参数高效微调 |
| 量化, Quantization, 压缩 | 量化技术 |
| 推理, Inference, 部署 | 推理部署 |
| 框架, Framework, 工具 | 框架工具 |
| 应用, Application, 任务 | 应用任务 |

## 分类演进追踪

### 1. 记录的事件类型

```json
{
  "event_type": "category_created",
  "timestamp": "2024-01-20T10:00:00",
  "details": {
    "category": "多模态模型",
    "description": "包含视觉-语言模型相关内容",
    "keywords": ["多模态", "vision-language", "llava"]
  }
}
```

```json
{
  "event_type": "category_merged",
  "timestamp": "2024-01-20T11:00:00",
  "details": {
    "target_category": "大语言模型",
    "merged_from": ["LLM文档", "语言模型"],
    "new_keywords": ["gpt", "llama", "bert", ...]
  }
}
```

```json
{
  "event_type": "category_split",
  "timestamp": "2024-01-20T12:00:00",
  "details": {
    "parent_category": "参数高效微调",
    "child_categories": ["LoRA", "QLoRA", "AdaLoRA"],
    "reason": "文档数量过多（30个），需要细分"
  }
}
```

### 2. 演进历史文件

`_category_evolution.json`:
```json
{
  "version": "1.0",
  "created_at": "2024-01-15T10:00:00Z",
  "events": [
    {
      "timestamp": "2024-01-15T10:00:00Z",
      "type": "initial_setup",
      "details": {
        "initial_categories": ["模型文档", "训练优化", "其他"]
      }
    },
    {
      "timestamp": "2024-01-16T14:30:00Z",
      "type": "category_created",
      "details": {
        "category": "大语言模型",
        "keywords": ["gpt", "llama", "mistral"]
      }
    },
    {
      "timestamp": "2024-01-17T09:15:00Z",
      "type": "category_merged",
      "details": {
        "merged": ["LLM文档", "大语言模型"],
        "kept": "大语言模型"
      }
    }
  ]
}
```

## 分类最佳实践

### 1. 初始化阶段

```bash
# 1. 批量处理文档
python scripts/batch_process.py ./docs ./knowledge-base

# 2. 查看初始分类
python scripts/knowledge_manager.py ./knowledge-base/_index.json stats

# 3. 如果"其他"分类过多，手动调整几个关键文档
python scripts/knowledge_manager.py ./knowledge-base/_index.json add doc.md
```

### 2. 成长阶段

```bash
# 每周运行一次优化
python scripts/knowledge_manager.py _index.json optimize

# 查看演进历史
python scripts/category_evolution_tracker.py _index.json --summary
```

### 3. 成熟阶段

```bash
# 定期检查是否需要细分
# 手动审查大分类
# 保持分类平衡
```

### 4. 维护原则

1. **不要过度细分** - 子分类至少要有5个文档
2. **保持一致性** - 使用统一的命名规范
3. **定期清理** - 删除空分类或合并小分类
4. **记录原因** - 每次重大调整都记录原因
5. **用户参与** - 重要调整征求用户确认

## 常见问题

### Q1: 分类太多怎么办？

A: 运行优化工具，合并相似分类：
```bash
python scripts/knowledge_manager.py _index.json optimize
```

### Q2: "其他"分类太大怎么办？

A: 检查"其他"分类中的文档，看是否有共同主题，考虑创建新分类。

### Q3: 如何处理跨领域文档？

A: 允许文档有多个关键词和主题，分类选择主要领域即可。元数据中会记录所有相关信息。

### Q4: 分类可以手动调整吗？

A: 可以。直接编辑文档的frontmatter中的`category`字段，然后运行：
```bash
python scripts/dynamic_category_manager.py _index.json --update
```

### Q5: 如何回滚分类变更？

A: 查看 `_category_evolution.json` 中的历史记录，手动恢复到之前的状态。

## 总结

动态分类体系的关键优势：

1. **自适应** - 随知识增长自然演进
2. **智能** - 自动检测和优化分类结构
3. **灵活** - 支持层级结构和动态调整
4. **可追溯** - 完整记录演进历史

通过合理使用动态分类，可以让知识库保持良好的组织结构，提高检索效率和用户体验。
