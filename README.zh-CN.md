# Scholar Workflow Skills

`scholar-workflow-skills` 是一个面向学术文献工作流的开源 `skills + tooling` 仓库，围绕 `arXiv`、Zotero、中文精读笔记和 Obsidian 导出展开。

英文说明见 [README.md](README.md)。

## 仓库内容

- `arxiv-discovery`：生成需要人工审核的 `arXiv` 候选论文队列
- `paper-cn-reader`：把单篇已选论文整理成结构化中文解读笔记
- `obsidian-sync`：把审核后的笔记渲染成适合 Obsidian 的 Markdown
- 若干辅助脚本，用于 `arXiv` 查询和笔记渲染
- 模板与示例输出，保证产物形态稳定

## 目录结构

```text
skills/      技能定义与参考文档
scripts/     确定性辅助脚本
templates/   笔记渲染模板
examples/    阅读流程的示例输出
tests/       脚本的最小回归测试
```

## 快速开始

运行测试：

```bash
python -m unittest discover -s tests -v
```

查询 arXiv：

```bash
python scripts/arxiv_query.py 'cat:cs.LG AND all:agent' --max-results 5
```

把结构化 JSON 渲染成 Zotero 笔记：

```bash
python scripts/render_zotero_note.py examples/sample_note.json
```

把结构化 JSON 渲染成 Obsidian 笔记：

```bash
python scripts/render_obsidian_note.py examples/sample_note.json
```

查看仓库自带的样例输入：

```bash
cat examples/sample_note.json
```

## 目标工作流

1. 从 `arXiv` 发现候选论文。
2. 人工筛选候选。
3. 将选中的论文收录进 Zotero。
4. 使用 `$paper-cn-reader` 生成结构化中文解读。
5. 使用 `$obsidian-sync` 将审核后的笔记渲染到 Obsidian。

## 非目标

- 全自动 Zotero 流水线
- 把浏览器抓取作为核心依赖
- 托管服务
- 无人工审核的全自动论文解读

## 当前状态

当前 v1 刻意保持小而稳，核心闭环是：

- API 优先的 `arXiv` 发现
- 人工确认的论文选择
- 结构化中文精读笔记
- 稳定的 Obsidian 渲染

## 开发说明

- 辅助脚本测试位于 `tests/`。
- skill 定义位于 `skills/`。
- 当前运行脚本只依赖 Python 标准库。
- 如果你要运行依赖 `PyYAML` 的外部 skill 校验器，需要在本地环境单独安装该依赖。
