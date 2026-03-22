# 工具使用指南

本文档详细说明所有可用工具的使用方法、参数和示例。

## 工具概览

| 工具 | 主要用途 | 推荐场景 |
|------|---------|---------|
| knowledge_manager.py | 一体化管理 | 日常使用 |
| batch_process.py | 批量处理 | 初始化知识库 |
| smart_retrieval.py | 独立检索 | 只需检索时 |
| ai_metadata_generator.py | 元数据生成 | 单文档处理 |
| dynamic_category_manager.py | 分类管理 | 优化分类 |
| category_evolution_tracker.py | 演进追踪 | 查看历史 |

## 1. knowledge_manager.py - 主工具

### 功能
一体化管理工具，整合所有核心功能。

### 命令

#### 添加文档
```bash
python scripts/knowledge_manager.py _index.json add <文档路径>
```

**功能**:
- 自动读取文档内容
- 生成AI专用元数据
- 动态分类建议
- 交互式确认（低置信度时）
- 保存到对应目录
- 更新索引
- 记录演进历史

**参数**:
- `--no-auto`: 禁用自动分类

**示例**:
```bash
# 基础用法
python scripts/knowledge_manager.py _index.json add new_ai_doc.md

# 禁用自动分类
python scripts/knowledge_manager.py _index.json add doc.md --no-auto
```

**输出示例**:
```
============================================================
添加文档: new_ai_doc.md
============================================================

[1/4] 生成AI专用元数据...
  - 分类建议: 大语言模型
  - AI领域: LLM, 微调技术
  - 难度等级: 中级

[2/4] 动态分类分析...
  - 推荐分类: 大语言模型
  - 置信度: 85.00%
  - 检测到的主题: 大语言模型, 微调

[3/4] 保存文档...
  ✓ 文档已保存到: ./knowledge-base/大语言模型/new_ai_doc.md

[4/4] 更新索引...
  ✓ 索引已更新

✅ 文档添加完成!
```

#### 智能检索
```bash
python scripts/knowledge_manager.py _index.json search "查询内容"
```

**功能**:
- 自动识别问题意图
- 扩展关键词
- 动态调整分类优先级
- 返回相关度最高的文档

**参数**:
- 无额外参数

**示例**:
```bash
# 概念理解
python scripts/knowledge_manager.py _index.json search "什么是LoRA？"

# 实践操作
python scripts/knowledge_manager.py _index.json search "如何微调LLaMA模型？"

# 技术选型
python scripts/knowledge_manager.py _index.json search "BERT和RoBERTa哪个好？"

# 问题排查
python scripts/knowledge_manager.py _index.json search "LoRA训练时显存不足怎么办"
```

#### 查看统计
```bash
python scripts/knowledge_manager.py _index.json stats
```

**功能**:
- 显示总分类数和总文档数
- 显示每个分类的详细信息
- 显示演进历史摘要

**输出示例**:
```
============================================================
知识库统计
============================================================

总分类数: 8
总文档数: 47

分类详情:
  大语言模型:
    - 文档数: 16
    - 关键词数: 8
    - 创建时间: 2024-01-15T10:00:00
  参数高效微调:
    - 文档数: 13
    - 关键词数: 6
  ...

Recent events:
  [2024-01-20 14:30] new_document: {'document': 'mixtral-guide.md', ...}
  [2024-01-20 10:15] category_created: {'category': '多模态模型', ...}
```

#### 优化分类
```bash
python scripts/knowledge_manager.py _index.json optimize
```

**功能**:
- 检查相似分类并建议合并
- 检查大分类并建议细分
- 交互式确认
- 生成优化报告

**交互流程**:
```
============================================================
优化分类体系
============================================================

[1/3] 检查相似分类...

发现 2 对相似分类:
  大语言模型 <-> LLM文档 (相似度: 85.50%)
  是否合并? (y/n/skip): y
  合并后的名称 (默认: 大语言模型): [回车]
  ✓ 已合并为: 大语言模型

[2/3] 检查是否需要细分...

  分类 '参数高效微调' 包含较多文档，建议细分:
    - 参数高效微调/LoRA: 8 个文档
    - 参数高效微调/QLoRA: 4 个文档
  是否创建子分类? (y/n): y
  ✓ 子分类创建功能开发中...

[3/3] 生成优化报告...
  ✓ 优化报告已生成: ./knowledge-base/optimization_report.md
```

## 2. batch_process.py - 批量处理

### 功能
快速批量处理大量文档，支持并行处理。

### 命令
```bash
python scripts/batch_process.py <输入目录> <输出目录> [选项]
```

### 参数
- `--workers N`: 并行工作进程数（默认：4）
- `--limit N`: 限制处理数量（用于测试）
- `--batch-size N`: 每批文档数（默认：20）

### 示例

#### 基础用法
```bash
python scripts/batch_process.py ./docs ./knowledge-base
```

#### 并行处理
```bash
python scripts/batch_process.py ./docs ./knowledge-base --workers 8
```

#### 测试模式
```bash
python scripts/batch_process.py ./docs ./output --limit 10
```

### 处理流程
1. 扫描所有Markdown文件
2. 并行生成元数据
3. 自动分类和组织
4. 生成检索索引

### 输出
```
找到 47 个markdown文件
进度: 100/47

处理完成! 共处理 47 个文档
索引已保存到 ./knowledge-base/_index.json
```

## 3. smart_retrieval.py - 独立检索

### 功能
独立的智能检索工具，当只需要检索功能时使用。

### 命令
```bash
python scripts/smart_retrieval.py _index.json "查询" [选项]
```

### 参数
- `--top-k N`: 返回结果数量（默认：5）
- `--detailed`: 显示详细信息（路径等）
- `--output FILE`: 导出结果到JSON文件

### 示例

#### 基础检索
```bash
python scripts/smart_retrieval.py _index.json "LoRA微调"
```

#### 详细模式
```bash
python scripts/smart_retrieval.py _index.json "如何部署模型" --detailed
```

#### 导出结果
```bash
python scripts/smart_retrieval.py _index.json "查询" --output results.json
```

#### 限制数量
```bash
python scripts/smart_retrieval.py _index.json "查询" --top-k 10
```

### 输出示例
```
============================================================
检索结果:
------------------------------------------------------------

1. [参数高效微调] LoRA参数高效微调技术详解
   相关度: 0.92
   描述: 深入介绍LoRA技术的原理、实现和应用场景...
   关键词: lora, peft, 微调, 参数高效, 低秩分解

2. [参数高效微调] 全量微调 vs 参数高效微调对比
   相关度: 0.87
   描述: 对比全量微调和PEFT方法的优劣...
   关键词: 全量微调, peft, 对比, 性能
```

## 4. ai_metadata_generator.py - 元数据生成

### 功能
为单个文档生成AI专用元数据。

### 命令
```bash
python scripts/ai_metadata_generator.py <文档路径> [--verbose]
```

### 参数
- `--verbose`: 显示详细输出

### 示例
```bash
python scripts/ai_metadata_generator.py doc.md --verbose
```

### 生成的字段
- `ai_domain`: AI领域标签
- `model_types`: 适用模型类型
- `frameworks`: 相关框架
- `techniques`: 技术标签
- `difficulty`: 难度等级
- `prerequisites`: 前置知识
- `related_tasks`: 相关任务

## 5. dynamic_category_manager.py - 分类管理

### 功能
动态分类体系管理工具。

### 命令

#### 查看统计
```bash
python scripts/dynamic_category_manager.py _index.json --stats
```

#### 查找相似分类
```bash
python scripts/dynamic_category_manager.py _index.json --find-similar
```

#### 建议合并
```bash
python scripts/dynamic_category_manager.py _index.json --suggest-merge
```

### 示例输出
```
============================================================
Category Evolution Summary
============================================================

Total categories: 8
Active categories: 7

Document distribution:
  大语言模型: 16 documents
    Age: 45.2 days
  参数高效微调: 13 documents
    Age: 30.5 days
  ...
```

## 6. category_evolution_tracker.py - 演进追踪

### 功能
可视化和分析分类演进历史。

### 命令

#### 查看摘要
```bash
python scripts/category_evolution_tracker.py _index.json --summary
```

#### 生成可视化
```bash
python scripts/category_evolution_tracker.py _index.json --visualize --output evolution.png
```

### 输出
- 时间线图：展示分类随时间的演进
- 网络图：展示分类之间的关系

## 工作流程推荐

### 初始化知识库
```bash
# 1. 批量处理
python scripts/batch_process.py ./docs ./knowledge-base

# 2. 查看统计
python scripts/knowledge_manager.py ./knowledge-base/_index.json stats

# 3. 优化分类
python scripts/knowledge_manager.py ./knowledge-base/_index.json optimize
```

### 日常使用
```bash
# 添加文档
python scripts/knowledge_manager.py _index.json add new-doc.md

# 检索知识
python scripts/knowledge_manager.py _index.json search "查询内容"

# 定期优化
python scripts/knowledge_manager.py _index.json optimize
```

### 高级用法
```bash
# 独立检索（详细模式）
python scripts/smart_retrieval.py _index.json "查询" --detailed --top-k 10

# 查看演进历史
python scripts/category_evolution_tracker.py _index.json --summary

# 生成可视化报告
python scripts/category_evolution_tracker.py _index.json --visualize
```

## 故障排除

### 问题1: 分类不准确
**解决**: 运行优化工具
```bash
python scripts/knowledge_manager.py _index.json optimize
```

### 问题2: 检索结果不理想
**解决**:
1. 使用更具体的查询
2. 尝试 `--detailed` 模式
3. 检查索引是否需要更新

### 问题3: 批量处理速度慢
**解决**:
```bash
# 增加并行数
python scripts/batch_process.py ./docs ./output --workers 8

# 分批处理
python scripts/batch_process.py ./docs ./output --limit 100
```

## 获取帮助

所有工具都支持 `--help` 参数：
```bash
python scripts/knowledge_manager.py --help
python scripts/batch_process.py --help
python scripts/smart_retrieval.py --help
```
