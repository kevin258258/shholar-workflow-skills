import argparse
import json
from pathlib import Path


DEFAULT_TEMPLATE = Path(__file__).resolve().parents[1] / "templates" / "zotero-note.md"


def render_zotero_note(data: dict, template_text: str | None = None) -> str:
    template = template_text or DEFAULT_TEMPLATE.read_text(encoding="utf-8")
    values = {
        "title_zh": data["title_zh"],
        "one_sentence_takeaway": data["one_sentence_takeaway"],
        "chinese_abstract": data["chinese_abstract"],
        "research_question": data["research_question"],
        "core_method": data["core_method"],
        "key_results": data["key_results"],
        "limitations": data["limitations"],
        "terminology_mapping_block": _format_terminology(data.get("terminology_mapping", [])),
        "relevance": data["relevance"],
        "follow_up_questions_block": _format_questions(data.get("follow_up_questions", [])),
    }
    return _render_template(template, values)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render a Zotero Markdown note from a structured JSON record.")
    parser.add_argument("input_json", help="Path to the structured note JSON file.")
    parser.add_argument("--template", default=str(DEFAULT_TEMPLATE))
    args = parser.parse_args()

    data = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
    template_text = Path(args.template).read_text(encoding="utf-8")
    print(render_zotero_note(data, template_text))


def _format_terminology(items: list[dict]) -> str:
    if not items:
        return "- 无"
    return "\n".join(f"- {item['term']}: {item['translation']}" for item in items)


def _format_questions(items: list[str]) -> str:
    if not items:
        return "- 无"
    return "\n".join(f"- {item}" for item in items)


def _render_template(template: str, values: dict[str, str]) -> str:
    output = template
    for key, value in values.items():
        output = output.replace(f"{{{{{key}}}}}", value)
    return output


if __name__ == "__main__":
    main()
