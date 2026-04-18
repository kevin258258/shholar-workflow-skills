# Scholar Workflow Skills

`scholar-workflow-skills` is a small open-source `skills + tooling` repository for academic literature workflows built around `arXiv`, Zotero, Chinese reading notes, and Obsidian export.

For Chinese documentation, see [README.zh-CN.md](README.zh-CN.md).

## What This Repository Covers

- `arxiv-discovery`: build a human-reviewed queue of arXiv candidates
- `paper-cn-reader`: turn one selected paper into a structured Chinese reading note
- `obsidian-sync`: render a reviewed note into an Obsidian-friendly Markdown file
- helper scripts for arXiv querying and note rendering
- templates and examples that keep outputs stable

## Repository Layout

```text
skills/      Skill definitions and references
scripts/     Deterministic helper scripts
templates/   Markdown templates for rendered notes
examples/    Example outputs for the reading workflow
tests/       Minimal regression tests for the scripts
```

## Quick Start

Run tests:

```bash
python -m unittest discover -s tests -v
```

Query arXiv:

```bash
python scripts/arxiv_query.py 'cat:cs.LG AND all:agent' --max-results 5
```

Render a Zotero note from a structured JSON file:

```bash
python scripts/render_zotero_note.py examples/sample_note.json
```

Render an Obsidian note from a structured JSON file:

```bash
python scripts/render_obsidian_note.py examples/sample_note.json
```

Use the bundled sample input:

```bash
cat examples/sample_note.json
```

## Intended Workflow

1. Discover candidate papers from `arXiv`.
2. Review candidates manually.
3. Ingest the selected paper into Zotero.
4. Use `$paper-cn-reader` to draft a structured Chinese note.
5. Use `$obsidian-sync` to render the reviewed note into Obsidian.

## Non-Goals

- full Zotero automation
- browser scraping as a core dependency
- hosted services
- fully automatic paper interpretation without review

## Current Status

This repository is intentionally small in v1. The core loop is:

- API-first `arXiv` discovery
- human-gated selection
- structured Chinese reading notes
- durable Obsidian rendering

## Development Notes

- Helper-script tests live under `tests/`.
- Skill definitions live under `skills/`.
- The repository currently uses only the Python standard library for runtime scripts.
- If you want to run external skill validators that depend on `PyYAML`, install that separately in your environment.
