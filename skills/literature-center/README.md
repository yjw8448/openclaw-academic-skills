# 文献中心 - 使用文档

## 🚀 快速开始

### 每日自动推送

已配置定时任务，每日 09:00 自动推送到飞书。

**手动触发**：
```bash
python3 /root/.openclaw/workspace/skills/literature-center/scripts/daily_push.py
```

### 文献检索

**基本检索**：
```bash
python3 /root/.openclaw/workspace/skills/literature-center/scripts/lit_search.py search "spine fusion" --limit 5
```

**指定数据库**：
```bash
# PubMed
python3 scripts/lit_search.py search "lumbar disc herniation" --source pm

# OpenAlex
python3 scripts/lit_search.py search "spine biomechanics" --source oa

# Semantic Scholar
python3 scripts/lit_search.py search "AI spine surgery" --source s2

# 全部数据库（自动去重）
python3 scripts/lit_search.py search "spine" --source all
```

**筛选条件**：
```bash
# 限制年份
python3 scripts/lit_search.py search "spine" --year 2024

# 限制数量
python3 scripts/lit_search.py search "spine" --limit 10
```

---

## 📅 周主题配置

编辑 `config/themes.json` 自定义周主题：

```json
{
  "themes": [
    {
      "name": "AI + 机器学习",
      "keywords": ["artificial intelligence", "machine learning", "deep learning"],
      "focus": "影像诊断、预后预测"
    },
    {
      "name": "有限元与生物力学",
      "keywords": ["finite element", "biomechanics", "spine modeling"],
      "focus": "脊柱建模、载荷分析"
    }
  ]
}
```

---

## 📌 文献管理

### 收藏文献

```bash
python3 scripts/manage.py add --doi "10.1186/ar629"
```

### 导出参考文献

```bash
# GB/T 7714 格式
python3 scripts/manage.py export --format gbt7714

# APA 格式
python3 scripts/manage.py export --format apa

# BibTeX 格式
python3 scripts/manage.py export --format bibtex
```

### 查看收藏

```bash
python3 scripts/manage.py list
```

---

## 🔧 配置说明

### 环境变量

创建 `.env` 文件或设置系统环境变量：

```bash
# API 访问邮箱（礼貌访问）
export USER_EMAIL="your-email@example.com"

# API Key（可选，提高限额）
export SEMANTIC_SCHOLAR_API_KEY="your-key"
export OPENALEX_API_KEY="your-key"

# 飞书推送配置
export FEISHU_USER_ID="ou_xxx"
```

### 定时任务配置

编辑 `/root/.openclaw/cron/jobs.json`：

```json
{
  "name": "📚 脊柱文献日报（文献中心）",
  "schedule": {
    "kind": "cron",
    "expr": "0 9 * * *",
    "tz": "Asia/Shanghai"
  },
  "enabled": true,
  "delivery": {
    "channel": "feishu",
    "to": "user:ou_xxx"
  }
}
```

---

## 📊 筛选标准

| 条件 | 默认值 | 说明 |
|------|--------|------|
| 期刊分区 | JCR Q1 | 优先高水平期刊 |
| 影响因子 | IF > 3 | 高质量文献 |
| 发表年份 | 近 1-2 年 | 保证时效性 |
| 引用次数 | > 50 | 高影响力（经典文献可放宽） |
| 每日推送 | 1 篇 | 精品筛选 |

---

## 🛠️ 故障排查

### 问题 1：API 请求失败
```bash
# 检查网络连接
curl https://api.openalex.org/works

# 检查 API Key
echo $OPENALEX_API_KEY
```

### 问题 2：飞书推送失败
```bash
# 检查 Gateway 状态
systemctl status openclaw

# 检查用户 ID 配置
cat /root/.openclaw/cron/jobs.json | grep -A 2 delivery
```

### 问题 3：文献质量为低
调整 `scripts/daily_push.py` 中的筛选条件：
```python
# 提高影响因子阈值
if paper['impact_factor'] < 5:  # 原来是 3
    continue
```

---

## 📚 支持的研究方向

### 脊柱外科核心领域
- 🤖 AI 与机器学习应用
- 🔬 有限元分析与生物力学
- 📷 医学影像与放射组学
- 🖨️ 3D 打印与个性化医疗
- 🔪 手术技术与临床疗效
- 📊 预后分析与风险评估

### 扩展领域
- 神经外科
- 骨科生物材料
- 康复医学
- 疼痛管理

---

*Last Updated: 2026-03-11*
