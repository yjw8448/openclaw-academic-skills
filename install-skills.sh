#!/bin/bash
# OpenClaw 批量技能安装脚本
# 用法：./install-skills.sh [skills-list.txt]

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_FILE="${1:-$SCRIPT_DIR/skills-list.txt}"
LOG_FILE="/tmp/skills-install-$(date +%Y%m%d-%H%M%S).log"

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "======================================"
echo "🦞 OpenClaw 批量技能安装脚本"
echo "======================================"
echo "技能清单：$SKILLS_FILE"
echo "日志文件：$LOG_FILE"
echo ""

# 检查技能清单文件是否存在
if [ ! -f "$SKILLS_FILE" ]; then
    echo -e "${RED}❌ 错误：技能清单文件不存在：$SKILLS_FILE${NC}"
    exit 1
fi

# 统计技能数量
TOTAL_SKILLS=$(wc -l < "$SKILLS_FILE" | tr -d ' ')
echo "📦 待安装技能数量：$TOTAL_SKILLS"
echo ""

# 计数器
INSTALLED=0
FAILED=0
SKIPPED=0
CURRENT=0

# 读取技能列表并逐个安装
while IFS= read -r skill || [ -n "$skill" ]; do
    # 跳过空行和注释
    [[ -z "$skill" || "$skill" =~ ^# ]] && continue
    
    CURRENT=$((CURRENT + 1))
    echo "[$CURRENT/$TOTAL_SKILLS] 正在安装：$skill"
    
    # 检查技能是否已安装
    if [ -d "$HOME/.openclaw/workspace/skills/$skill" ]; then
        echo -e "${YELLOW}⚠️  已存在，跳过：$skill${NC}"
        SKIPPED=$((SKIPPED + 1))
        echo "[$CURRENT/$TOTAL_SKILLS] $skill - SKIPPED (already exists)" >> "$LOG_FILE"
        continue
    fi
    
    # 尝试安装技能（优先 skillhub，失败则用 clawhub）
    if npx skillhub install "$skill" >> "$LOG_FILE" 2>&1; then
        echo -e "${GREEN}✅ 安装成功：$skill${NC}"
        INSTALLED=$((INSTALLED + 1))
        echo "[$CURRENT/$TOTAL_SKILLS] $skill - INSTALLED (skillhub)" >> "$LOG_FILE"
    elif npx clawhub install "$skill" >> "$LOG_FILE" 2>&1; then
        echo -e "${GREEN}✅ 安装成功 (clawhub): $skill${NC}"
        INSTALLED=$((INSTALLED + 1))
        echo "[$CURRENT/$TOTAL_SKILLS] $skill - INSTALLED (clawhub)" >> "$LOG_FILE"
    else
        echo -e "${RED}❌ 安装失败：$skill${NC}"
        FAILED=$((FAILED + 1))
        echo "[$CURRENT/$TOTAL_SKILLS] $skill - FAILED" >> "$LOG_FILE"
    fi
    
    # 延迟一下，避免触发速率限制
    sleep 1
    
done < "$SKILLS_FILE"

# 输出统计
echo ""
echo "======================================"
echo "📊 安装完成统计"
echo "======================================"
echo -e "${GREEN}✅ 成功：$INSTALLED${NC}"
echo -e "${YELLOW}⚠️  跳过：$SKIPPED${NC}"
echo -e "${RED}❌ 失败：$FAILED${NC}"
echo "📝 详细日志：$LOG_FILE"
echo ""

# 如果有失败的，输出失败列表
if [ $FAILED -gt 0 ]; then
    echo "失败的技能列表："
    grep "FAILED" "$LOG_FILE" | cut -d' ' -f3-
fi

echo ""
echo "安装完成！🎉"
