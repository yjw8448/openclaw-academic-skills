---
name: academic-citation-master
description: Master Academic Citation Manager - Integrated 5 citation tools for comprehensive academic writing support (整合 5 个引用工具的学术写作助手)
user-invocable: true
version: 1.0.0
tags:
  - academic-writing
  - citation-management
  - citation-verification
  - literature-search
  - bibtex-generation
  - ai-powered
author: Integrated from 5 GitHub projects
license: MIT/Apache 2.0
---

# Academic Citation Master | 学术引用大师

## 🎯 项目简介

**Academic Citation Master** 是一个综合性的学术引用管理工具，整合了 5 个顶级 GitHub 引用项目的核心功能：

| 来源项目 | 核心功能 | 整合模块 |
|----------|----------|----------|
| **CiteAgent** | AI 驱动的自动引用生成 | 智能引用插入 |
| **VeriExCite** | 引用真实性验证 | 引用验证器 |
| **ScholarCopilot** | 学术写作助手 | 写作建议 + 引用推荐 |
| **Citation Assistant** | 语义化文献检索 | 文献搜索 + 质量评估 |
| **Academic Citation Network** | 引用网络分析 | 引用关系可视化 |

---

## ✨ 核心功能

### 1️⃣ 智能引用插入（来自 CiteAgent）

**功能说明：**
- 使用 AI（Gemini/Upstage）分析论文上下文
- 自动在适当位置插入 `\cite{}` 标签
- 通过 Semantic Scholar 搜索相关文献
- 自动生成 BibTeX 条目

**使用方法：**
```python
from academic_citation_master import CiteAgent

agent = CiteAgent(api_key="your_gemini_key", provider="gemini")

# 自动为 LaTeX 文档添加引用
result = agent.auto_cite_latex(
    latex_content="Your LaTeX content here...",
    num_citations=5
)

print(result['cited_latex'])
print(result['bibtex_entries'])
```

**配置选项：**
```yaml
llm:
  provider: "gemini"  # 或 "upstage"
  model: "gemini-2.0-flash"
  
semantic_scholar:
  api_key: "your_s2_key"  # 可选，免费 100 次/天
```

---

### 2️⃣ 引用真实性验证（来自 VeriExCite）

**功能说明：**
- 从 PDF 提取参考文献列表
- 使用 Google Gemini 解析引用信息
- 通过 Crossref、Google Scholar、Arxiv 验证引用真实性
- 识别潜在的 AI 编造引用

**使用方法：**
```python
from academic_citation_master import VeriExCite

verifier = VeriExCite(gemini_api_key="your_key")

# 验证 PDF 论文中的引用
verified_count, warning_count, warnings, explanations = verifier.verify_pdf(
    pdf_path="paper.pdf"
)

print(f"✅ 已验证：{verified_count} 条")
print(f"⚠️ 警告：{warning_count} 条")
if warnings:
    print("潜在编造引用：")
    for w in warnings:
        print(f"  - {w}")
```

**验证流程：**
1. 提取 PDF 参考文献部分
2. 解析每条引用为结构化数据（标题、作者、DOI 等）
3. 在 Crossref、OpenAlex、Google Scholar、Arxiv 中搜索
4. 生成验证报告（CSV 格式）

**输出示例：**
```csv
Reference,Status,Source,DOI,Explanation
[1] Smith et al., 2020,verified,Crossref,10.1038/s41586-020-2649-2,Found in Crossref
[2] Zhang et al., 2021,warning,Not found,DOI not resolved
```

---

### 3️⃣ 学术写作建议（来自 ScholarCopilot）

**功能说明：**
- **Next-3-Sentence 建议**：根据上下文生成后续 3 句话
- **完整章节续写**：自动生成完整章节
- **实时引用推荐**：写作过程中推荐相关文献
- **一键插入引用**：选择并插入引用，自动生成 BibTeX

**使用方法：**
```python
from academic_citation_master import ScholarCopilot

copilot = ScholarCopilot(model_path="TIGER-Lab/ScholarCopilot-v1")

# 生成后续 3 句话
suggestions = copilot.generate_next_sentences(
    context="Your existing paragraph...",
    num_sentences=3
)

# 推荐引用
citations = copilot.suggest_citations(
    context="Your writing context...",
    num_citations=5
)

# 生成 BibTeX
bibtex = copilot.generate_bibtex(citations)
```

**技术特点：**
- 统一模型架构，动态切换检索和生成
- 使用隐藏状态确定引用点
- 从语料库检索相关论文
- 保持文本连贯性

---

### 4️⃣ 语义化文献检索（来自 Citation Assistant）

**功能说明：**
- 基于 Semantic Scholar API（2 亿 + 文献）
- 语义化搜索，理解上下文
- 多维度质量评估（CCF 分级、JCR 分区、影响因子、H-index）
- DOI→BibTeX 强制校验，杜绝 AI 幻觉

**使用方法：**
```python
from academic_citation_master import CitationAssistant

assistant = CitationAssistant(s2_api_key="your_key")

# 语义化搜索
results = assistant.semantic_search(
    query="distal radius fracture robot reduction",
    limit=10,
    year_range="2020-2025"
)

# 质量评估
for paper in results:
    print(f"标题：{paper['title']}")
    print(f"期刊：{paper['venue']} (CCF: {paper['ccf_rank']}, IF: {paper['impact_factor']})")
    print(f"作者 H-index: {paper['authors'][0]['h_index']}")
    print(f"引用量：{paper['citation_count']}")
    print(f"BibTeX:\n{paper['bibtex']}")
```

**质量评估维度：**
| 维度 | 说明 |
|------|------|
| **CCF 分级** | A/B/C 类期刊/会议 |
| **JCR 分区** | Q1/Q2/Q3/Q4 |
| **中科院分区** | 1 区/2 区/3 区/4 区 |
| **影响因子** | Journal Impact Factor |
| **作者 H-index** | 第一作者学术影响力 |
| **引用量** | 论文被引次数 |

**可用脚本：**
```bash
# 论文搜索
bash scripts/s2_search.sh "distal radius fracture" 10

# 批量搜索
bash scripts/s2_bulk_search.sh "robot surgery" "2020-2025" 20

# 作者 H-index 查询
bash scripts/author_info.sh "18119920"

# 期刊查询
bash scripts/venue_info.sh "The Lancet"

# CCF 分级查询
bash scripts/ccf_lookup.sh "CVPR"

# 影响因子查询
bash scripts/if_lookup.sh "Nature"

# DOI 转 BibTeX
bash scripts/doi2bibtex.sh "10.1038/nature14539"

# CrossRef 搜索（备用）
bash scripts/crossref_search.sh "deep learning" 10
```

---

### 5️⃣ 引用网络分析（来自 Academic Citation Network）

**功能说明：**
- 构建论文引用网络
- 检测社区结构（Community Structure）
- 可视化引用关系
- 识别关键论文（高中心性）

**使用方法：**
```python
from academic_citation_master import CitationNetwork

network = CitationNetwork(mongodb_uri="mongodb://localhost:27017")

# 构建引用网络
network.build_citation_network(
    papers=paper_list,  # 论文列表
    citations=citation_list  # 引用关系
)

# 检测社区结构
communities = network.detect_communities(
    method="louvain",  # 或 "label_propagation"
    resolution=1.0
)

# 可视化
network.visualize_network(
    output_path="citation_network.html",
    layout="force_directed"
)

# 识别关键论文
key_papers = network.find_key_papers(
    metric="betweenness_centrality",
    top_k=10
)
```

**网络分析指标：**
| 指标 | 说明 |
|------|------|
| **Degree Centrality** | 被引次数最多的论文 |
| **Betweenness Centrality** | 连接不同社区的关键论文 |
| **Closeness Centrality** | 传播速度最快的论文 |
| **PageRank** | 综合影响力评分 |
| **Community Detection** | 识别研究子领域 |

---

## 🚀 快速开始

### 安装

```bash
# 克隆仓库
git clone https://github.com/your-org/academic-citation-master.git
cd academic-citation-master

# 创建 Conda 环境
conda create -n citation-master python=3.10
conda activate citation-master

# 安装依赖
pip install -r requirements.txt
```

### 配置

创建 `config.yaml`：
```yaml
# API 配置
api_keys:
  gemini: "your_gemini_api_key"
  upstage: "your_upstage_api_key"
  semantic_scholar: "your_s2_api_key"  # 可选
  
# LLM 配置
llm:
  provider: "gemini"  # 或 "upstage"
  model: "gemini-2.0-flash"

# 数据库配置
mongodb:
  uri: "mongodb://localhost:27017"
  database: "citation_network"

# 验证配置
verification:
  sources:
    - crossref
    - openalex
    - google_scholar
    - arxiv
  min_confidence: 0.7  # 最小置信度
```

### 使用示例

#### 示例 1：自动为论文添加引用

```python
from academic_citation_master import AcademicCitationMaster

master = AcademicCitationMaster(config_path="config.yaml")

# 自动添加引用
result = master.auto_cite_paper(
    paper_path="my_paper.pdf",
    num_citations=30,
    output_path="cited_paper.pdf"
)

print(f"添加了 {result['num_citations_added']} 处引用")
print(f"生成了 {result['num_bibtex']} 条 BibTeX")
```

#### 示例 2：验证引用真实性

```python
from academic_citation_master import CitationVerifier

verifier = CitationVerifier()

# 验证论文引用
report = verifier.verify_paper(
    paper_path="student_thesis.pdf",
    output_csv="verification_report.csv"
)

print(f"已验证：{report['verified']} 条")
print(f"警告：{report['warnings']} 条")
print(f"潜在编造：{report['fabricated']} 条")
```

#### 示例 3：学术写作助手

```python
from academic_citation_master import WritingAssistant

assistant = WritingAssistant()

# 生成写作建议
suggestions = assistant.suggest_next_sentences(
    context="This study investigates...",
    num_sentences=3
)

# 推荐引用
citations = assistant.recommend_citations(
    context="distal radius fracture reduction robot",
    min_citations=50,
    year_min=2020
)

# 插入引用并生成 BibTeX
final_text, bibtex = assistant.insert_citations(
    text="Your text...",
    citations=citations
)
```

#### 示例 4：文献检索与质量评估

```python
from academic_citation_master import LiteratureSearch

search = LiteratureSearch()

# 语义化搜索
results = search.search(
    query="桡骨远端骨折 复位机器人",
    filters={
        'year_min': 2020,
        'citation_min': 10,
        'ccf_rank': ['A', 'B'],
        'jcr_quartile': ['Q1', 'Q2']
    }
)

# 输出推荐报告
for i, paper in enumerate(results, 1):
    print(f"[{i}] {paper['title']}")
    print(f"    期刊：{paper['venue']} (CCF: {paper['ccf_rank']}, IF: {paper['impact_factor']})")
    print(f"    引用：{paper['citation_count']}, 作者 H-index: {paper['h_index']}")
    print(f"    推荐理由：{paper['recommendation_reason']}")
```

#### 示例 5：引用网络分析

```python
from academic_citation_master import CitationNetworkAnalyzer

analyzer = CitationNetworkAnalyzer()

# 构建网络
network = analyzer.build_network(
    papers=50,  # 50 篇论文
    time_range="2020-2025"
)

# 检测社区
communities = analyzer.detect_communities(network)
print(f"检测到 {len(communities)} 个研究社区")

# 可视化
analyzer.visualize(
    network=network,
    communities=communities,
    output_path="network_viz.html"
)

# 识别关键论文
key_papers = analyzer.find_key_papers(
    network=network,
    top_k=10
)
print("关键论文：")
for paper in key_papers:
    print(f"  - {paper['title']} (被引：{paper['citations']})")
```

---

## 📊 功能对比

| 功能 | CiteAgent | VeriExCite | ScholarCopilot | Citation Assistant | Citation Network | **整合版** |
|------|-----------|------------|----------------|-------------------|------------------|------------|
| 自动引用插入 | ✅ | ❌ | ✅ | ❌ | ❌ | ✅ |
| 引用验证 | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ |
| 写作建议 | ❌ | ❌ | ✅ | ❌ | ❌ | ✅ |
| 文献检索 | ❌ | ❌ | ✅ | ✅ | ❌ | ✅ |
| 质量评估 | ❌ | ❌ | ❌ | ✅ | ❌ | ✅ |
| 网络分析 | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ |
| BibTeX 生成 | ✅ | ❌ | ✅ | ✅ | ❌ | ✅ |
| DOI 验证 | ❌ | ✅ | ❌ | ✅ | ❌ | ✅ |

---

## 🔧 高级配置

### 自定义验证源

```yaml
verification:
  sources:
    - name: crossref
      priority: 1
      timeout: 10
    - name: openalex
      priority: 2
      timeout: 10
      mailto: "your.email@example.com"
    - name: google_scholar
      priority: 3
      timeout: 15
    - name: arxiv
      priority: 4
      timeout: 5
```

### 自定义质量评估权重

```yaml
quality_assessment:
  weights:
    citation_count: 0.3
    h_index: 0.2
    impact_factor: 0.2
    ccf_rank: 0.15
    jcr_quartile: 0.15
  
  ccf_scores:
    A: 1.0
    B: 0.7
    C: 0.4
  
  jcr_scores:
    Q1: 1.0
    Q2: 0.7
    Q3: 0.4
    Q4: 0.2
```

### 自定义引用插入策略

```yaml
citation_insertion:
  strategy: "balanced"  # conservative, balanced, aggressive
  
  conservative:
    min_confidence: 0.9
    min_citations: 100
    max_per_paragraph: 2
  
  balanced:
    min_confidence: 0.7
    min_citations: 50
    max_per_paragraph: 4
  
  aggressive:
    min_confidence: 0.5
    min_citations: 20
    max_per_paragraph: 6
```

---

## 📝 使用场景

### 场景 1：论文写作

```
1. 使用 Writing Assistant 生成初稿
2. 使用 Literature Search 查找相关文献
3. 使用 Auto-Cite 自动添加引用
4. 使用 Citation Verifier 验证引用真实性
5. 导出 BibTeX 用于 LaTeX
```

### 场景 2：论文审阅

```
1. 使用 Citation Verifier 验证投稿论文引用
2. 使用 Citation Network 分析引用关系
3. 识别关键参考文献是否遗漏
4. 生成审阅报告
```

### 场景 3：文献综述

```
1. 使用 Literature Search 检索特定主题
2. 使用 Quality Assessment 筛选高质量文献
3. 使用 Citation Network 识别研究社区
4. 自动生成综述框架
```

### 场景 4：学术不端检测

```
1. 使用 Citation Verifier 检查引用真实性
2. 识别 AI 编造的虚假引用
3. 生成验证报告作为证据
4. 辅助学术诚信审查
```

---

## ⚠️ 注意事项

### API 限制

| API | 免费额度 | 付费方案 |
|-----|----------|----------|
| Google Gemini | 1500 次/天 | $0.002/1K tokens |
| Semantic Scholar | 100 次/天 | 联系官方 |
| Crossref | 无限制 | 免费 |
| OpenAlex | 无限制 | 免费 |

### 隐私保护

- **VeriExCite 模式**：仅发送参考文献部分到 LLM，不上传全文
- **本地处理**：所有分析可在本地完成
- **数据加密**：API 密钥加密存储

### 引用规范

- 本工具辅助引用管理，不替代人工审阅
- 建议人工核查关键引用
- 遵循目标期刊的引用格式要求

---

## 📚 依赖项目

本项目整合了以下优秀开源项目：

1. **CiteAgent** - https://github.com/KyuDan1/citeAgent
2. **VeriExCite** - https://github.com/ykangw/VeriExCiting
3. **ScholarCopilot** - https://github.com/TIGER-AI-Lab/ScholarCopilot
4. **Citation Assistant** - https://github.com/ZhangNy301/citation-assistant
5. **Academic Citation Network** - https://github.com/huangy22/Academic_Citation_Network

感谢所有原作者的贡献！

---

## 📄 许可证

本项目采用 MIT/Apache 2.0 双许可证。各子模块遵循原有许可证。

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📧 联系方式

- **项目主页**：https://github.com/your-org/academic-citation-master
- **问题反馈**：https://github.com/your-org/academic-citation-master/issues
- **技术支持**：citation-master@example.com

---

*最后更新：2026-03-10*
