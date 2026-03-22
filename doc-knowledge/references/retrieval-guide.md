# 渐进式披露检索指南

## 检索原理

渐进式披露（Progressive Disclosure）是一种信息架构策略，从概览到细节逐层深入，避免一次性加载过多信息。

## 三级检索架构

### Level 1: 分类层 (Category Level)

**触发时机**: 用户提出宽泛的问题，需要了解知识库覆盖范围

**检索内容**: `_index.json` 中的 `categories` 数组

**示例查询**:
- "你有哪些方面的文档？"
- "知识库里有什么内容？"
- "我想了解系统设计相关的内容"

**操作方式**:
```python
# 读取索引文件
index = json.loads(read_file("_index.json"))

# 展示分类概览
for cat in index["categories"]:
    print(f"- {cat['name']}: {cat['description'][:50]}...")
```

### Level 2: 文档列表层 (Document List Level)

**触发时机**: 用户问题指向特定领域，需要找到具体文档

**检索内容**: `_index.json` 中的 `documents` 数组，按分类过滤

**示例查询**:
- "关于用户认证有什么文档？"
- "微服务相关的文章在哪？"
- "我想看前端性能优化的内容"

**操作方式**:
```python
# 根据关键词或分类筛选文档
relevant_docs = [
    doc for doc in index["documents"]
    if matches_query(doc, user_query)
]

# 展示文档摘要
for doc in relevant_docs:
    print(f"- {doc['name']}")
    print(f"  {doc['description'][:100]}...")
    print(f"  关键词: {', '.join(doc['keywords'])}")
```

### Level 3: 完整内容层 (Full Content Level)

**触发时机**: 确定目标文档后，需要获取详细信息

**检索内容**: 完整的 `.md` 文件内容

**示例查询**:
- "详细讲讲用户认证系统设计"
- "打开微服务拆分策略那篇文档"
- "给我看JWT认证的完整实现"

**操作方式**:
```python
# 读取完整文档
doc_path = selected_doc["path"]
content = read_file(doc_path)

# 文档已包含元数据，直接展示
```

## 检索流程示例

### 场景1: 探索式检索

```
用户: "我需要了解系统的认证机制"

Step 1 - 分类层:
  检查 categories，发现 "系统架构" 分类匹配

Step 2 - 文档列表层:
  过滤 "系统架构" 下的文档，发现:
  - 用户认证系统设计
  - OAuth2集成指南
  - API安全最佳实践

Step 3 - 完整内容层:
  用户选择 "用户认证系统设计"
  读取完整文档内容
```

### 场景2: 精确检索

```
用户: "JWT token怎么刷新？"

Step 1 - 关键词匹配:
  直接在 documents 中搜索 "JWT", "token", "刷新"

Step 2 - 定位文档:
  发现 "用户认证系统设计" 包含相关内容

Step 3 - 读取并提取:
  读取文档，定位到token刷新相关章节
```

## 检索优化技巧

### 1. 关键词扩展
- "登录" → 同时搜索 "认证", "authentication", "登录"
- "数据库" → 同时搜索 "DB", "存储", "持久化"

### 2. 语义匹配
- "怎么让系统更快" → 匹配 "性能优化" 相关文档
- "防止被攻击" → 匹配 "安全" 相关文档

### 3. 分类联想
- 用户问 "前端" → 同时检查 "UI设计", "用户体验" 等相关分类

## 索引结构参考

```json
{
  "version": "1.0",
  "generated_at": "2024-01-15T10:00:00Z",
  "root_path": "/docs",

  "categories": [
    {
      "name": "系统架构",
      "description": "系统架构设计相关文档",
      "keywords": ["架构", "设计", "微服务"],
      "doc_count": 5,
      "path": "系统架构/"
    }
  ],

  "documents": [
    {
      "name": "用户认证系统设计",
      "description": "介绍基于JWT的用户认证系统架构设计...",
      "keywords": ["认证", "JWT", "安全"],
      "category": "系统架构",
      "path": "系统架构/用户认证系统设计.md"
    }
  ]
}
```

## 与模型交互的Prompt模板

### Level 1 检索Prompt
```
我有以下知识分类：
[分类列表]

用户问题：{user_query}
请判断应该查看哪个分类？
```

### Level 2 检索Prompt
```
在"{category}"分类下有以下文档：
[文档名称和描述列表]

用户问题：{user_query}
请推荐最相关的文档（最多3个）。
```

### Level 3 检索Prompt
```
以下是文档"{doc_name}"的内容：
{doc_content}

用户问题：{user_query}
请基于文档内容回答问题。
```
