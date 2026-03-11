#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
骨科脊柱文献每日推送脚本
根据周主题自动搜索并推送一篇精品文献
支持飞书推送
"""

import os
import sys
import json
import requests
from datetime import datetime, timedelta

# 飞书配置
FEISHU_APP_ID = "cli_a92421899239dcb5"
FEISHU_APP_SECRET = "N35orUfVMHkibiysOGcaIckvgtgx0Lft"
FEISHU_CHAT_ID = "oc_1e8da7d1091dfcb32731b7d786a9e633"  # 从 inbound context 获取

# 周主题配置
WEEKLY_THEMES = {
    1: {
        "name": "AI + 机器学习",
        "keywords": [
            "spine artificial intelligence deep learning",
            "spinal imaging machine learning",
            "spine surgery planning AI"
        ]
    },
    2: {
        "name": "有限元与生物力学",
        "keywords": [
            "spine finite element biomechanics",
            "spinal loading analysis",
            "vertebral stress finite element"
        ]
    },
    3: {
        "name": "影像学创新",
        "keywords": [
            "spine radiomics deep learning",
            "spinal imaging segmentation",
            "vertebral MRI CT analysis"
        ]
    },
    4: {
        "name": "3D 打印与个性化",
        "keywords": [
            "spine 3D printing implant",
            "spinal surgery patient specific",
            "spinal navigation AR"
        ]
    }
}

def get_week_number():
    """获取当前是第几周（按月计算）"""
    today = datetime.now()
    week = (today.day - 1) // 7 + 1
    return ((week - 1) % 4) + 1

def get_weekday_theme():
    """根据星期几获取主题倾向"""
    weekday = datetime.now().weekday()
    if weekday == 0:  # 周一
        return "hot", "🔥 前沿热点"
    elif weekday == 2:  # 周三
        return "deep", "📚 深度研究"
    elif weekday == 4:  # 周五
        return "applied", "💡 应用导向"
    else:
        return "general", "📖 综合方向"

def search_papers(keywords, limit=5):
    """搜索文献（使用 OpenAlex API）"""
    papers = []
    
    # 脊柱相关关键词（用于二次过滤）
    spine_keywords = ["spine", "spinal", "vertebral", "vertebra", "vertebrae", "lumbar", "thoracic", "cervical", "scoliosis"]
    
    for keyword in keywords:
        try:
            # 直接用 URL 参数，搜索时加上 spine 确保相关性
            full_search = f"spine {keyword}"
            url = f"https://api.openalex.org/works?search={full_search.replace(' ', '%20')}&sort=cited_by_count:desc&per_page={limit*2}&mailto=spine_research@example.com"
            
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                for work in data.get("results", []):
                    title = work.get("title", "").lower()
                    
                    # 确保标题包含脊柱相关关键词
                    if not any(sk in title for sk in spine_keywords):
                        continue
                    
                    year = work.get("publication_year", 0)
                    citations = work.get("cited_by_count", 0)
                    
                    # 筛选：2024 年后的新论文，或引用数>10 的经典论文
                    if year >= 2024 or citations >= 10:
                        paper = {
                            "title": work.get("title", ""),
                            "doi": work.get("doi", ""),
                            "year": year,
                            "authors": [a.get("display_name", "") for a in work.get("authorships", [])[:3]],
                            "journal": work.get("host_venue", {}).get("display_name", "") if work.get("host_venue") else "",
                            "citations": citations,
                            "keyword": keyword
                        }
                        papers.append(paper)
        except Exception as e:
            print(f"搜索关键词 '{keyword}' 失败：{e}", file=sys.stderr)
            continue
    
    # 去重（按 DOI）
    seen_dois = set()
    unique_papers = []
    for p in papers:
        if p["doi"] and p["doi"] not in seen_dois:
            seen_dois.add(p["doi"])
            unique_papers.append(p)
    
    # 按引用数排序
    unique_papers.sort(key=lambda x: x["citations"], reverse=True)
    
    return unique_papers[:limit]

def format_push_message(paper, theme_name, weekday_label, weekday_emoji):
    """格式化推送消息（Markdown）"""
    today = datetime.now().strftime("%Y-%m-%d")
    
    message = f"""
{weekday_emoji} **骨科脊柱文献每日推送** | {today}

📌 **本周主题：** {theme_name}
🎯 **今日方向：** {weekday_label}

---

**📄 论文标题：**
{paper['title']}

**✍️ 作者：**
{', '.join(paper['authors'])}

**📊 期刊：** {paper['journal']}
**📅 年份：** {paper['year']}
**🔗 DOI：** {paper['doi']}
**📈 引用：** {paper['citations']} 次

---

💡 **推荐理由：**
本周主题为"{theme_name}"，本文在该方向具有较高影响力，值得深入研读。

---
*自动推送 | 骨科脊柱研究助手*
"""
    return message.strip()

def get_feishu_access_token():
    """获取飞书 access token"""
    url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
    payload = {
        "app_id": FEISHU_APP_ID,
        "app_secret": FEISHU_APP_SECRET
    }
    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data.get("tenant_access_token", "")
    except Exception as e:
        print(f"获取飞书 token 失败：{e}", file=sys.stderr)
    return ""

def send_to_feishu(message):
    """发送消息到飞书群"""
    token = get_feishu_access_token()
    if not token:
        print("❌ 无法获取飞书 access token", file=sys.stderr)
        return False
    
    # 使用群聊 API
    url = f"https://open.feishu.cn/open-apis/im/v1/chats/{FEISHU_CHAT_ID}/messages"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # 简单的文本消息
    payload = {
        "msg_type": "text",
        "content": json.dumps({
            "text": message
        })
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        result = response.json() if response.status_code == 200 else {}
        print(f"飞书响应：{response.status_code} - {result}", file=sys.stderr)
        if response.status_code == 200 and result.get("code") == 0:
            print("✅ 飞书推送成功", file=sys.stderr)
            return True
        else:
            print(f"❌ 飞书推送失败：{result}", file=sys.stderr)
    except Exception as e:
        print(f"❌ 飞书推送异常：{e}", file=sys.stderr)
    
    return False

def main():
    # 获取当前周主题
    week_num = get_week_number()
    theme = WEEKLY_THEMES[week_num]
    weekday_key, weekday_label = get_weekday_theme()
    
    print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"📌 第{week_num}周主题：{theme['name']}")
    print(f"🎯 今日方向：{weekday_label}")
    print("-" * 50)
    
    # 搜索文献
    papers = search_papers(theme["keywords"], limit=3)
    
    if not papers:
        # 如果没找到，放宽条件再试一次
        print("⚠️ 未找到符合条件的文献，尝试放宽条件...", file=sys.stderr)
        papers = search_papers(theme["keywords"], limit=10)
    
    if not papers:
        print("❌ 仍未找到符合条件的文献", file=sys.stderr)
        sys.exit(1)
    
    # 选择最佳论文（引用数最高）
    best_paper = papers[0]
    
    # 格式化消息
    emoji_map = {"hot": "🔥", "deep": "📚", "applied": "💡", "general": "📖"}
    emoji = emoji_map.get(weekday_key, "📖")
    message = format_push_message(best_paper, theme["name"], weekday_label, emoji)
    
    # 输出到 stdout
    print(message)
    
    print("-" * 50)
    print(f"✅ 文献搜索完成", file=sys.stderr)
    
    # 保存到日志
    log_dir = "/tmp/openclaw"
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, "spine-literature-push.log")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"\n{'='*50}\n")
        f.write(f"{datetime.now().isoformat()}\n")
        f.write(message + "\n")
    
    # 同时保存为 JSON
    json_file = os.path.join(log_dir, "spine-literature-latest.json")
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(best_paper, f, ensure_ascii=False, indent=2)
    
    print("-" * 50)
    print(f"✅ 文献推送完成")

if __name__ == "__main__":
    main()
