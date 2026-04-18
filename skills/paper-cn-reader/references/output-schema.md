# Paper CN Reader Output Schema

Use this order unless the user explicitly requests a different shape.

## Sections

1. `title_zh`
2. `one_sentence_takeaway`
3. `chinese_abstract`
4. `research_question`
5. `core_method`
6. `key_results`
7. `limitations`
8. `terminology_mapping`
9. `relevance`
10. `follow_up_questions`

## Terminology Rules

- Keep model names, datasets, and benchmark names in English.
- Translate generic terms into Chinese when the meaning is stable.
- For ambiguous terms, use `English: 中文解释`.

## Minimal JSON Shape

```json
{
  "title_zh": "面向 Agent 工作流的结构化测试",
  "one_sentence_takeaway": "结构化测试可以让工作流自动化更稳定。",
  "chinese_abstract": "本文研究如何提升工作流自动化的可靠性。",
  "research_question": "如何在 agent 工作流中稳定验证行为？",
  "core_method": "使用固定的失败-通过-渲染流水线。",
  "key_results": "实验显示结构化测试降低了回归概率。",
  "limitations": "目前样本覆盖面有限。",
  "terminology_mapping": [
    {"term": "workflow", "translation": "工作流"}
  ],
  "relevance": "可直接用于文献工作流技能开发。",
  "follow_up_questions": [
    "是否适用于大规模批处理？"
  ]
}
```
