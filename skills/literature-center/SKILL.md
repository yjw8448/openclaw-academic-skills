---
name: literature-center
version: 1.0.0
description: 统一文献中心 - 整合每日推送、文献检索、文献管理功能
author: OpenClaw
tags: [文献, 学术, 脊柱, 检索, 推送]
---

# Literature Center - 统一文献中心 📚

整合了原有的 spine-literature-push、spine-literature、literature-review 三大功能。

---

## 🎯 功能列表

### 1️⃣ 每日文献推送（自动）

**触发**：每日 09:00 自动执行

**功能**：
- 📅 周主题轮换（4 周一循环）
- 🔍 智能筛选（JCR Q1 区，高引用）
- 📧 自动推送到飞书
- 📊 支持脊柱专科方向

**周主题**：
| 周次 | 主题 | 重点 |
|------|------|------|
| 第 1 周 | 🤖 AI+ 机器学习 | 影像诊断、预后预测 |
| 第 2 周 | 🔬 有限元与生物力学 | 脊柱建模、内固定 |
| 第 3 周 | 📷 影像学创新 | 放射组学、深度学习 |
| 第 4 周 | 🖨️ 3D 打印与个性化 | 定制植入物、AR 导航 |

---

### 2️⃣ 文献检索（手动）

**触发词**：
- "检索文献"、"查文献"、"找论文"
- "PubMed"、"脊柱"、"spine"
- "文献综述"、"research"

**支持数据库**：
- ✅ PubMed（生物医学）
- ✅ OpenAlex（综合学术）
- ✅ Semantic Scholar（高质量引用）
- ✅ Crossref（DOI 精确查找）

**筛选条件**：
- 年份范围
- 影响因子
- 引用次数
- 研究方向

---

### 3️⃣ 文献管理

**功能**：
- 📌 收藏重要文献
- 📤 导出参考文献格式（GB/T 7714、APA、MLA）
- 📋 生成文献列表
- 🔍 搜索已收藏文献

---

## 📝 使用示例

### 每日推送
```
查看今日文献推送
```

### 文献检索
```
检索脊柱融合术后并发症的最新文献
PubMed 检索：adjacent segment disease after lumbar fusion
帮我找 2024 年关于 AI 在脊柱外科应用的论文
```

### 文献管理
```
收藏这篇文献
导出参考文献格式
查看我的收藏列表
```

---

## 🔧 技术实现

- **文献搜索**：OpenAlex API + PubMed + Semantic Scholar
- **推送平台**：飞书（OpenClaw 定时任务）
- **脚本语言**：Python 3
- **依赖**：`requests`

---

## 📊 配置说明

### 环境变量
```bash
# 文献检索配置
export USER_EMAIL="your-email@example.com"  # API 礼貌访问
export SEMANTIC_SCHOLAR_API_KEY=""  # 可选
export OPENALEX_API_KEY=""  # 可选

# 推送配置
export FEISHU_USER_ID="ou_xxx"  # 飞书用户 ID
```

### 定时任务
```cron
# 每日文献推送 09:00
0 9 * * * python3 /root/.openclaw/workspace/skills/literature-center/scripts/daily_push.py
```

---

## 📁 目录结构

```
literature-center/
├── SKILL.md              # 技能说明
├── README.md             # 使用文档
├── scripts/
│   ├── daily_push.py     # 每日推送脚本
│   ├── search.py         # 文献检索脚本
│   └── manage.py         # 文献管理脚本
├── config/
│   └── themes.json       # 周主题配置
└── data/
    └── favorites.json    # 收藏文献
```

---

*Created: 2026-03-11 | Version: 1.0.0*
