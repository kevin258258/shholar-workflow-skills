---
name: arxiv-discovery
description: Build a human-reviewed candidate queue from arXiv topics, categories, authors, and time windows. Use when Codex needs to discover recent papers from arXiv without automatically ingesting them into Zotero or writing final notes.
---

# arXiv Discovery

Use this skill to turn topic definitions into a lightweight candidate list for review. This skill is for discovery, not for deep reading.

## Workflow

1. Clarify the search target:
   - keywords
   - author names
   - arXiv categories
   - time window
2. Read the query patterns in [query-patterns.md](references/query-patterns.md).
3. Query arXiv through [arxiv_query.py](../../scripts/arxiv_query.py).
4. Return a compact candidate queue with enough information for a human to decide whether to ingest each paper.
5. Stop before Zotero ingestion unless the user explicitly asks for the next step.

## Required Candidate Fields

Every returned candidate should include:
- arXiv ID
- title
- authors
- publication date
- categories
- summary
- PDF URL
- why it matches the request

## Search Rules

- Prefer API-driven discovery over webpage scraping.
- Keep queries narrow enough that a human can review the results.
- If the user asks for ongoing tracking, save or restate the exact query definition so it can be reused later.
- When the result set is large, rank candidates instead of dumping everything.

## Non-Goals

Do not do these by default:
- automatic Zotero ingestion
- automatic Chinese note generation
- broad web scraping across unrelated sources

## Output Style

Keep discovery output short and decision-oriented. The candidate queue should help the user answer one question: which papers are worth reading next?
