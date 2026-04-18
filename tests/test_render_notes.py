import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from scripts.render_obsidian_note import render_obsidian_note
from scripts.render_zotero_note import render_zotero_note


SAMPLE_NOTE = {
    "title_zh": "面向 Agent 工作流的结构化测试",
    "original_title": "Structured Testing for Agentic Workflows",
    "authors": ["Alice Example", "Bob Example"],
    "year": 2024,
    "source": "arXiv",
    "arxiv_id": "2404.01234",
    "zotero_key": "ABCD1234",
    "zotero_url": "zotero://select/library/items/ABCD1234",
    "arxiv_url": "https://arxiv.org/abs/2404.01234",
    "tags": ["paper", "agents"],
    "status": "reading",
    "one_sentence_takeaway": "结构化测试可以让工作流自动化更稳定。",
    "chinese_abstract": "本文研究如何提升工作流自动化的可靠性。",
    "research_question": "如何在 agent 工作流中稳定验证行为？",
    "core_method": "使用固定的失败-通过-渲染流水线。",
    "key_results": "实验显示结构化测试降低了回归概率。",
    "limitations": "目前样本覆盖面有限。",
    "terminology_mapping": [
        {"term": "workflow", "translation": "工作流"},
        {"term": "regression", "translation": "回归"},
    ],
    "relevance": "可直接用于文献工作流技能开发。",
    "follow_up_questions": [
        "是否适用于大规模批处理？",
        "如何和 Zotero 插件联动？",
    ],
    "my_focus": "关注模板稳定性和双语输出。",
    "connected_topics": ["Agent Systems", "Research Automation"],
}


class RenderNotesTests(unittest.TestCase):
    def test_render_zotero_note_includes_core_sections(self) -> None:
        output = render_zotero_note(SAMPLE_NOTE)

        self.assertIn("# 面向 Agent 工作流的结构化测试", output)
        self.assertIn("## 一句话结论", output)
        self.assertIn("- workflow: 工作流", output)
        self.assertIn("## 值得追问的问题", output)

    def test_render_obsidian_note_includes_frontmatter_and_links(self) -> None:
        output = render_obsidian_note(SAMPLE_NOTE)

        self.assertIn("title: 面向 Agent 工作流的结构化测试", output)
        self.assertIn("zotero_key: ABCD1234", output)
        self.assertIn("Zotero: zotero://select/library/items/ABCD1234", output)
        self.assertIn("- [[Agent Systems]]", output)


if __name__ == "__main__":
    unittest.main()
