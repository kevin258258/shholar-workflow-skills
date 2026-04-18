# arXiv Query Patterns

Use `search_query` syntax that stays small enough for manual review.

## Common Patterns

### Category + keyword

```text
cat:cs.LG AND all:agent
```

### Multi-keyword topic

```text
all:"retrieval augmented generation" OR all:RAG
```

### Author + topic

```text
au:"Yoshua Bengio" AND all:alignment
```

## Ranking Guidance

- If the query is broad, sort by submitted date and only return a small window.
- If the user asks for recent papers, prefer a short time window over a large page size.
- Include the reason each paper was selected so the user can review quickly.

## Candidate Queue Shape

Each item should expose:
- `arxiv_id`
- `title`
- `authors`
- `published`
- `categories`
- `summary`
- `pdf_url`
- `match_reason`
