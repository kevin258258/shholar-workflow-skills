import argparse
import json
from pathlib import Path


DEFAULT_TEMPLATE = Path(__file__).resolve().parents[1] / "templates" / "obsidian-note.md"


def render_obsidian_note(data: dict, template_text: str | None = None) -> str:
    template = template_text or DEFAULT_TEMPLATE.read_text(encoding="utf-8")
    values = {
        "title_zh": data["title_zh"],
        "original_title": data["original_title"],
        "authors_block": _format_frontmatter_list(data.get("authors", [])),
        "year": str(data["year"]),
        "source": data["source"],
        "arxiv_id": data["arxiv_id"],
        "zotero_key": data["zotero_key"],
        "tags_block": _format_frontmatter_list(data.get("tags", [])),
        "status": data["status"],
        "zotero_url": data["zotero_url"],
        "arxiv_url": data["arxiv_url"],
        "one_sentence_takeaway": data["one_sentence_takeaway"],
        "core_method": data["core_method"],
        "my_focus": data["my_focus"],
        "connected_topics_block": _format_wikilinks(data.get("connected_topics", [])),
    }
    return _render_template(template, values)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render an Obsidian Markdown note from a structured JSON record.")
    parser.add_argument("input_json", help="Path to the structured note JSON file.")
    parser.add_argument("--template", default=str(DEFAULT_TEMPLATE))
    args = parser.parse_args()

    data = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
    template_text = Path(args.template).read_text(encoding="utf-8")
    print(render_obsidian_note(data, template_text))


def _format_frontmatter_list(items: list[str]) -> str:
    if not items:
        return "  -"
    return "\n".join(f"  - {item}" for item in items)


def _format_wikilinks(items: list[str]) -> str:
    if not items:
        return "- [[Inbox]]"
    return "\n".join(f"- [[{item}]]" for item in items)


def _render_template(template: str, values: dict[str, str]) -> str:
    output = template
    for key, value in values.items():
        output = output.replace(f"{{{{{key}}}}}", value)
    return output


if __name__ == "__main__":
    main()
