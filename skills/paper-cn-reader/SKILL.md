---
name: paper-cn-reader
description: Generate structured Chinese reading notes for a selected research paper, preserving the paper's core method, results, limitations, and terminology. Use when Codex needs to read a paper from Zotero metadata, PDF text, or selected sections and produce a reusable Chinese note for Zotero or Obsidian.
---

# Paper CN Reader

Produce a stable Chinese reading artifact from one selected paper. Use this skill after the paper has already been chosen for deep reading.

## Workflow

1. Confirm the paper is worth reading deeply.
2. Gather the minimum source material:
   - title
   - authors
   - abstract
   - PDF text or selected sections
   - optional user research context
3. Read the schema in [output-schema.md](references/output-schema.md).
4. Draft the note in the schema order instead of free-form prose.
5. Keep important English terms next to Chinese translations.
6. If the user wants a Zotero note, render the result through [render_zotero_note.py](../../scripts/render_zotero_note.py) and [zotero-note.md](../../templates/zotero-note.md).

## Required Output

Always include these sections:
- Chinese title
- one-sentence takeaway
- Chinese abstract
- research question
- core method
- key experiments and results
- limitations and risks
- terminology mapping
- relevance to current research
- follow-up questions

Do not skip sections silently. If the paper does not contain enough evidence for a section, say that directly.

## Reading Rules

- Prefer the abstract, introduction, method, and conclusion when time is limited.
- Do not invent claims that are not supported by the text.
- Separate what the paper states from what you infer.
- Preserve benchmark names, model names, and datasets in English when the Chinese equivalent is unstable.
- Keep the note compact enough to compare across multiple papers later.

## Deliverables

For human-readable output, follow the example in [paper-cn-reader-output.md](../../examples/paper-cn-reader-output.md).

For machine-rendered output, produce a JSON-like field set that can fill:
- [zotero-note.md](../../templates/zotero-note.md)
- [obsidian-note.md](../../templates/obsidian-note.md)

## Escalation Rules

- If only metadata is available, write a metadata-limited note and label it clearly.
- If the user asks for a full Chinese translation of the entire paper, say this skill is optimized for structured interpretation, not line-by-line translation.
- If the paper includes equations or terms where translation may distort meaning, preserve the original term and add the Chinese explanation beside it.
