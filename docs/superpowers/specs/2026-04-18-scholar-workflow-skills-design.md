# Scholar Workflow Skills Design

> Scope: open-source `skills + tooling` repository for academic literature workflows, built first for Codex/OpenAI-style `SKILL.md` skills and designed to expand later.

**Goal:** Create a standalone repository at `/home/tfx/scholar-workflow-skills` that packages a reusable academic-paper workflow around `arXiv`, Zotero, Chinese reading notes, and Obsidian export.

**Primary constraints:**
- The repo is not a Zotero data directory and should stay separate from runtime data.
- The first target is Codex/OpenAI-style skills; multi-ecosystem compatibility can come later.
- The initial release should focus on reusable skills plus deterministic helper scripts.
- The workflow should optimize for short-term deep reading and leave room for long-term batch discovery.

## Repository Positioning

This repository is not a plugin and not a monolithic app. It is a workflow package.

It should contain:
- portable skills with clear trigger descriptions
- thin, deterministic helper scripts
- note templates that keep outputs stable
- examples that make the repo understandable without a long setup session

It should not try to become:
- a full Zotero client
- a browser crawler framework
- a hosted service
- a tightly coupled app with hidden state

The core value is reuse: the same paper-reading flow should be callable by another agent instance without rediscovering the process each time.

## Supported Workflow

The repository should support this canonical path:

1. Discover a candidate paper from `arXiv`
2. Review it manually
3. Ingest it into Zotero
4. Generate a structured Chinese reading note
5. Sync the reviewed note into Obsidian

The workflow is deliberately human-gated. Automatic discovery is useful, but automatic note creation without review will quickly degrade quality and pollute the knowledge base.

## Why a Separate Repository

Keeping this work under `/home/tfx/Zotero` is the wrong boundary. Zotero data changes constantly, contains local state, and is a poor surface for publishing reusable automation. A separate repository gives:

- clean version control
- clearer ownership of skills and scripts
- a publishable README
- stable examples and templates
- less risk of mixing code with personal library data

## First-Version Architecture

The first release should be organized around three skills and a small tooling layer.

### Skills

- `paper-cn-reader`
- `obsidian-sync`
- `arxiv-discovery`

### Tooling

- `scripts/arxiv_query.py`
- `scripts/render_obsidian_note.py`
- `scripts/render_zotero_note.py`

### Templates

- `templates/obsidian-note.md`
- `templates/zotero-note.md`

### Examples

- `examples/paper-cn-reader-output.md`
- `examples/obsidian-note-output.md`

These pieces map cleanly to the actual workflow: discovery, interpretation, and note rendering stay separate.

## Skill Boundaries

### `paper-cn-reader`

**Purpose:** Produce structured Chinese reading notes from a selected paper.

**Inputs:**
- paper metadata
- abstract
- PDF text or selected sections
- optional user research context

**Outputs:**
- a stable Markdown reading note
- content suitable for both Zotero notes and Obsidian notes

**Required sections:**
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

**Why it deserves a skill:** This is the highest-value repeatable reasoning pattern in the workflow. A fixed structure makes notes comparable across papers and keeps the repo opinionated in a useful way.

### `obsidian-sync`

**Purpose:** Render a reviewed structured note into an Obsidian-friendly Markdown note.

**Inputs:**
- structured note from `paper-cn-reader`
- Zotero key or item link
- `arXiv` link
- tags and topic labels

**Outputs:**
- Obsidian note with stable frontmatter
- outbound links back to Zotero and `arXiv`
- topic links for later graph growth

**Why it deserves a skill:** The rendering logic is reusable, while the format should remain stable and thin. This is exactly the kind of workflow glue that belongs in a skill plus template.

### `arxiv-discovery`

**Purpose:** Turn search definitions into a candidate list for human review.

**Inputs:**
- keywords
- categories
- authors
- time window

**Outputs:**
- lightweight candidate queue

**Why it should stay lightweight at first:** Discovery logic changes with research interests. Formalizing it too aggressively in v1 would create maintenance overhead before the patterns have stabilized.

## What Is Explicitly Out of Scope for v1

- fully automatic Zotero ingestion
- browser automation as a core dependency
- large-scale paper clustering
- automatic graph-building in Obsidian
- multi-agent orchestration baked into the repo
- support for every literature source beyond `arXiv`

These can come later, but shipping them in v1 would turn a workflow repo into a fragile product.

## Repository Layout

The initial structure should be:

```text
scholar-workflow-skills/
├── README.md
├── docs/
│   └── superpowers/
│       └── specs/
│           └── 2026-04-18-scholar-workflow-skills-design.md
├── skills/
│   ├── paper-cn-reader/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   └── agents/
│   ├── obsidian-sync/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   └── agents/
│   └── arxiv-discovery/
│       ├── SKILL.md
│       ├── references/
│       └── agents/
├── scripts/
│   ├── arxiv_query.py
│   ├── render_obsidian_note.py
│   └── render_zotero_note.py
├── templates/
│   ├── obsidian-note.md
│   └── zotero-note.md
└── examples/
    ├── paper-cn-reader-output.md
    └── obsidian-note-output.md
```

This structure keeps skill logic, deterministic tooling, and output templates separate.

## README Requirements

The repo README should do real work, not just list files.

It should include:
- repository purpose
- supported workflow
- what each skill does
- what each script does
- quick-start usage
- limitations and non-goals
- a small end-to-end example

It should avoid:
- long product-style marketing copy
- vague claims about automation
- hidden assumptions about local Zotero state

## Skill Authoring Rules

Each v1 skill should follow these rules:

- `SKILL.md` frontmatter only contains `name` and `description`
- descriptions must say what the skill does and when to use it
- resource files stay one level away from `SKILL.md`
- scripts are used only where determinism matters
- templates hold formatting decisions instead of bloating `SKILL.md`

This keeps the skills small enough to remain loadable while still being useful.

## Canonical Output Shapes

### `paper-cn-reader`

```md
# {{title_zh}}

## One-Sentence Takeaway
...

## Chinese Abstract
...

## Research Question
...

## Core Method
...

## Key Experiments and Results
...

## Limitations and Risks
...

## Terminology Mapping
- term: 中文

## Relevance to My Research
...

## Follow-up Questions
...
```

### `obsidian-sync`

```md
---
title: ...
original_title: ...
authors: [...]
year: 2026
source: arXiv
arxiv_id: ...
zotero_key: ...
tags:
  - paper
  - topic
status: reading
---

# {{title_zh}}

Original title: ...
Zotero: ...
arXiv: ...

## One-Sentence Takeaway
...

## Core Method
...

## My Focus
...

## Connected Topics
- [[Topic A]]
- [[Topic B]]
```

## Release Priorities

Release order should be:

1. Create repository skeleton
2. Add `paper-cn-reader`
3. Add `obsidian-sync`
4. Add lightweight `arxiv-discovery`
5. Add helper scripts and templates
6. Write the README around a real example

This order puts the core reading workflow first and discovery polish second.

## Open-Source Posture

The repository should be written as if others will read and reuse it:

- keep assumptions explicit
- avoid hardcoding personal paths into skills
- prefer sample values over private defaults
- keep examples realistic but sanitized

Open source should be a design constraint from day one, not a cleanup step later.

## Decision

The repository name is `scholar-workflow-skills`.

The repository type is `skills + tooling repo`.

The first compatibility target is Codex/OpenAI-style skills, with multi-ecosystem support deferred.

The v1 focus is:
- `paper-cn-reader`
- `obsidian-sync`
- lightweight `arxiv-discovery`
- minimal deterministic scripts
- strong README and examples
