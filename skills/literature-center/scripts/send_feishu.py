#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
读取文献推送 JSON 并发送到飞书
"""

import json
import os
import sys

def main():
    json_file = "/tmp/openclaw/spine-literature-latest.json"
    
    if not os.path.exists(json_file):
        print("❌ 文献 JSON 文件不存在", file=sys.stderr)
        sys.exit(1)
    
    with open(json_file, "r", encoding="utf-8") as f:
        paper = json.load(f)
    
    # 生成飞书消息
    message = f"""📚 **骨科脊柱文献每日推送**

**📄 标题：** {paper['title']}

**✍️ 作者：** {', '.join(paper['authors']) if paper['authors'] else '未知'}

**📊 期刊：** {paper['journal'] if paper['journal'] else '未知'}
**📅 年份：** {paper['year']}
**🔗 DOI：** {paper['doi']}
**📈 引用：** {paper['citations']} 次

💡 推荐阅读！"""
    
    print(message)

if __name__ == "__main__":
    main()
