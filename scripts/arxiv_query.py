import argparse
import json
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET


ATOM_NS = {"atom": "http://www.w3.org/2005/Atom"}


def parse_feed(feed_xml: str) -> list[dict]:
    root = ET.fromstring(feed_xml)
    records: list[dict] = []

    for entry in root.findall("atom:entry", ATOM_NS):
        arxiv_id = _strip_arxiv_id(_text(entry, "atom:id"))
        records.append(
            {
                "arxiv_id": arxiv_id,
                "title": _normalize_whitespace(_text(entry, "atom:title")),
                "summary": _normalize_whitespace(_text(entry, "atom:summary")),
                "authors": [
                    _normalize_whitespace(author.text or "")
                    for author in entry.findall("atom:author/atom:name", ATOM_NS)
                    if (author.text or "").strip()
                ],
                "published": _text(entry, "atom:published"),
                "updated": _text(entry, "atom:updated"),
                "pdf_url": _pdf_url(entry),
                "categories": [
                    category.attrib["term"]
                    for category in entry.findall("atom:category", ATOM_NS)
                    if category.attrib.get("term")
                ],
            }
        )

    return records


def build_query_url(search_query: str, start: int, max_results: int) -> str:
    params = urllib.parse.urlencode(
        {
            "search_query": search_query,
            "start": start,
            "max_results": max_results,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
        }
    )
    return f"https://export.arxiv.org/api/query?{params}"


def fetch_feed(search_query: str, start: int, max_results: int) -> list[dict]:
    url = build_query_url(search_query, start, max_results)
    with urllib.request.urlopen(url, timeout=30) as response:
        payload = response.read().decode("utf-8")
    return parse_feed(payload)


def main() -> None:
    parser = argparse.ArgumentParser(description="Query the arXiv API and print candidate records as JSON.")
    parser.add_argument("search_query", help="arXiv API search_query string, e.g. cat:cs.LG AND all:agent")
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--max-results", type=int, default=10)
    args = parser.parse_args()

    records = fetch_feed(args.search_query, args.start, args.max_results)
    print(json.dumps(records, ensure_ascii=False, indent=2))


def _strip_arxiv_id(value: str) -> str:
    return value.rstrip("/").split("/")[-1]


def _text(entry: ET.Element, path: str) -> str:
    node = entry.find(path, ATOM_NS)
    return node.text.strip() if node is not None and node.text else ""


def _normalize_whitespace(value: str) -> str:
    return " ".join(value.split())


def _pdf_url(entry: ET.Element) -> str:
    for link in entry.findall("atom:link", ATOM_NS):
        if link.attrib.get("title") == "pdf":
            return link.attrib.get("href", "")
    return ""


if __name__ == "__main__":
    main()
