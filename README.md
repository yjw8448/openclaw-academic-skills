# OpenClaw Academic Skills | 学术科研技能包

版本：v1.0.0  
发布日期：2026-03-11  
作者：yjw8448

---

## 📚 包含技能

本技能包包含 v1.0.0 版本的所有学术科研相关技能：

### 引用管理
- **academic-citation-manager** - 专业引用管理（支持 APA/MLA/Chicago/GB/T 7714/IEEE/Harvard）
- **academic-citation-master** - AI 驱动的引用管理（整合 5 个顶级工具）
- **literature-review** - 多引擎文献搜索（Semantic Scholar+OpenAlex+Crossref+PubMed）

### 论文写作
- **academic-writing-refiner** - 顶会论文润色（NeurIPS/ICML/ACL/CVPR 等）
- **paper-engineering-assistant** - 三层架构自动化写作

### 论文阅读
- **arxiv-reader** - Arxiv 论文分类阅读
- **paper-parse** - 双模式深度研读
- **mineru** - PDF/Word/PPT → Markdown（支持公式表格）

### 文献管理
- **literature-center** - 统一文献中心（推送 + 检索 + 管理）

---

## 🚀 快速开始

### 方式 1：批量安装（推荐）

```bash
# 1. 下载技能包
gh release download v1.0.0 --repo yjw8448/openclaw-academic-skills

# 2. 解压
tar -xzf academic-skills-v1.0.0.tar.gz

# 3. 运行安装脚本
cd openclaw-academic-skills
chmod +x install-skills.sh
./install-skills.sh
```

### 方式 2：手动复制

```bash
# 将 skills 目录复制到 OpenClaw 工作区
cp -r skills/* ~/.openclaw/workspace/skills/
```

---

## 📋 技能清单

详见 `skills-list.txt`

---

## 🔧 依赖说明

| 技能 | 需要 API Key | 备注 |
|------|-------------|------|
| academic-citation-manager | ❌ 无需 | Crossref 免费 |
| academic-citation-master | ✅ Gemini/Upstage | 可选 Semantic Scholar |
| academic-writing-refiner | ❌ 无需 | 纯文本处理 |
| arxiv-reader | ✅ LLM_API_KEY | 需要 LLM 配置 |
| mineru | ✅ MinerU Token | 官网申请 https://mineru.net/ |
| literature-center | ❌ 无需 | 公开 API |

---

## 📝 更新日志

### v1.0.0 (2026-03-11)
- 初始发布
- 包含 9 个学术科研技能
- 支持完整的论文写作工作流

---

## 📄 许可证

MIT License

---

## 🔗 相关链接

- [OpenClaw 官方文档](https://docs.openclaw.ai)
- [SkillHub 技能市场](https://clawhub.com)
- [GitHub 仓库](https://github.com/yjw8448/openclaw-academic-skills)
