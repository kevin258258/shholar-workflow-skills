---
name: obsidian-sync
description: Render a reviewed paper note into an Obsidian-friendly Markdown file with stable frontmatter, Zotero backlinks, arXiv links, and topic wikilinks. Use when Codex needs to turn a structured reading note into a durable Obsidian note instead of re-summarizing the paper.
---

# Obsidian Sync

Convert a reviewed structured paper note into an Obsidian note that is stable, linkable, and easy to search later.

## Workflow

1. Start from a reviewed structured note, ideally produced by `$paper-cn-reader`.
2. Read the field conventions in [note-conventions.md](references/note-conventions.md).
3. Render the note through [render_obsidian_note.py](../../scripts/render_obsidian_note.py) and [obsidian-note.md](../../templates/obsidian-note.md).
4. Keep the note thin: do not re-interpret the paper during sync.
5. Preserve links back to the Zotero item and the arXiv page.

## Required Fields

The input note must provide:
- Chinese title
- original title
- authors
- year
- source
- arXiv ID
- Zotero key
- tags
- status
- one-sentence takeaway
- core method
- my focus
- connected topics

## Sync Rules

- Use frontmatter for stable metadata.
- Use `[[wikilinks]]` only for notes that are intended to exist in the vault.
- Keep topic links short and reusable.
- Do not move or rename Zotero identifiers during rendering.
- If some optional fields are missing, keep the note valid instead of failing noisily.

## Non-Goals

This skill does not:
- summarize the paper again
- decide which paper is worth keeping
- build a full knowledge graph automatically

## Output Style

Aim for notes that are easy to scan in Obsidian:
- frontmatter first
- core takeaway near the top
- explicit backlinks
- small set of connected topics
