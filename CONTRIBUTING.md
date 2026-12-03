# 贡献指南

感谢你对本项目的兴趣！欢迎任何形式的贡献。

---

## 📋 贡献方式

### 🐛 报告 Bug
如果你发现了问题，请在 GitHub 提交 Issue，并包含：
- 复现步骤
- 期望行为
- 实际行为
- 环境信息（Python 版本、操作系统等）
- 错误日志

### ✨ 提交新功能
1. 先提交 Issue 讨论你的想法
2. 确认方案后 Fork 项目
3. 提交 Pull Request

### 📝 改进文档
文档优化、错别字修正、翻译等都非常欢迎。

---

## 🚀 贡献流程

### 1. 环境准备

本仓库以 Markdown 文档为主体，**没有需要安装的 Python 包**（没有 `pyproject.toml`，
也不需要 `pip install -e .`）。只有预览文档站时才需要装三个构建依赖：

```bash
# Fork 并克隆项目
git clone https://github.com/luckysun001/ai-education.git
cd ai-education

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 仅构建/预览文档站时需要
pip install -r requirements-docs.txt
```

### 2. 本地预览

```bash
# 把散落在各子项目目录的 Markdown 汇总到临时 docs/（该目录不入库）
python scripts/sync_docs.py
mkdocs serve                     # 默认 http://127.0.0.1:8000
```

### 3. 提交前检查

- ✅ 内部相对链接有效：`python .github/scripts/check_links.py`
- ✅ 站点能严格构建（断链或警告即失败，与 CI 一致）：
  `python scripts/sync_docs.py && mkdocs build --strict`
- ✅ 新增的文档已登记到 `mkdocs.yml` 的 `nav`，否则不会出现在站点上
- ✅ Commit Message 清晰有意义

> 如果新增了 Python 脚本（如工具脚本），请遵循 PEP 8 并保持无第三方依赖，
> 以免又给"纯文档仓"引入安装步骤。

PR 标题格式：
```
<类型>: <简短描述>

类型：feat / fix / docs / style / refactor / chore
```

示例：
```
docs: 补充提示词工程的失败案例分析
feat: 新增医疗行业 AI 应用场景
fix: 修复金融章节的失效链接
```

---

## 📐 内容贡献规范

> 三个子项目各自带了更细的写作规范，改到对应目录时请一并参考：
> [AI 行业应用百宝箱](ai-industry-toolkit/CONTRIBUTING.md) ·
> [AI 职业技能加速器](ai-career-accelerator/CONTRIBUTING.md) ·
> [无代码 AI 实验室](no-code-ai-lab/CONTRIBUTING.md)

### Prompt 模板贡献规范

如果你贡献新的 Prompt 模板：
1. 确保 Prompt 经过实测，效果稳定
2. 附上 2-3 个真实的输入输出示例
3. 说明适用场景和注意事项
4. 标注推荐使用的模型（GPT-4、Claude、通义千问等）

### 文档贡献规范

- 语言清晰简洁，避免技术术语堆砌
- 面向普通用户，默认读者不懂技术
- 每个步骤都有明确的操作指引
- 配上截图和示例会更好

---

## 🤝 行为准则

- 保持友好和尊重
- 接受建设性批评
- 关注对社区最有利的事情
- 耐心解答问题

---

## 📄 许可证

通过贡献，你同意你的贡献将根据项目的开源许可证进行许可。

---

## 💬 有问题？

如果有任何疑问，欢迎提交 Issue 或者发邮件联系维护者。

**感谢你的贡献！** 🎉
