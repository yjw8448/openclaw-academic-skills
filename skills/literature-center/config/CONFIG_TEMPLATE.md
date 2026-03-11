# 文献中心配置模板

## 环境变量配置

复制此文件为 `.env` 并填写实际值：

```bash
# ===== API 配置 =====

# 用户邮箱（用于 API 礼貌访问）
USER_EMAIL=your-email@example.com

# Semantic Scholar API Key（可选，提高限额）
SEMANTIC_SCHOLAR_API_KEY=

# OpenAlex API Key（可选）
OPENALEX_API_KEY=

# PubMed API（无需 Key）

# ===== 推送配置 =====

# 飞书用户 ID
FEISHU_USER_ID=ou_xxx

# 推送时间（cron 格式）
PUSH_SCHEDULE="0 9 * * *"

# ===== 筛选条件 =====

# 最低影响因子
MIN_IMPACT_FACTOR=3.0

# 最低引用次数
MIN_CITATIONS=50

# 年份范围（最近 N 年）
YEAR_RANGE=2

# 每日推送数量
MAX_DAILY_PAPERS=1
```

---

## 周主题自定义

编辑 `config/themes.json` 自定义主题：

```json
{
  "themes": [
    {
      "week": 1,
      "name": "你的主题名称",
      "icon": "🎯",
      "keywords": ["keyword1", "keyword2"],
      "focus": "研究方向说明"
    }
  ]
}
```

---

## 定时任务配置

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
  },
  "payload": {
    "kind": "agentTurn",
    "message": "执行文献推送脚本"
  }
}
```

---

*Created: 2026-03-11*
