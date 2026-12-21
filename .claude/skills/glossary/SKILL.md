---
name: glossary
description: Build or update a project's translation glossary for one target language (authors/<author>/projects/<project>/<target>/glossary.md) — names, places, setting-specific and technical terms, cultural references, recurring expressions. Any language pair. Use before translating or when new terms appear.
argument-hint: <author>/<project> [<target language>]
---

# Glossary

Arguments: `$ARGUMENTS` = `<author>/<project>`, then the target language name (English, lowercase, hyphens: e.g. `catalan`; see Languages in `CLAUDE.md`), which can be left out when the project has one target. A bare `<project>` is fine when only one author has it; if empty, list `authors/*/projects/` and ask. `A` = `authors/<author>`, `P` = `A/projects/<project>`, `T` = `P/<target>`.

Target: `T/glossary.md`.

## Steps

0. **Setup.** If the target isn't in `P/project.json` or `A/<target>-rules.md` is missing, run `/setup <author>/<project> <target>` first. If `T/brief.md` is missing, suggest running `/brief <author>/<project> <target>` first.
1. Read `P/project.json`, `A/<target>-rules.md`, then `P/brief.md`, `T/brief.md` and `A/style.md` (precedents for this target language) if they exist. Only terms that occur in `P/source/` go into the glossary. Read the existing glossary if any — **never overwrite a decided entry**; only add or flag. Other targets' glossaries can show which source terms needed an entry, but never copy their renderings.
2. Read the full source text in `P/source/` (the text files, not `source/chunks/`) in one pass (no chunking). Collect candidates that recur or that must be rendered the same way every time:
   - **Characters**: names, nicknames, diminutives, titles, forms of address. If the source language inflects names, record each name's base form and the target form to use.
   - **Places**: real and invented.
   - **Setting**: technical, professional, historical, regional or invented vocabulary specific to the story's world.
   - **Cultural references**: institutions, food, customs, idioms, quotations, brands — anything with a culture-specific load.
   - **Recurring expressions**: leitmotifs, catchphrases, symbolic words the author repeats on purpose.
   Skip ordinary vocabulary with no consistency risk.
3. For each term propose a target-language rendering with a strategy: *keep* (proper nouns, usually), *translate*, *adapt*, or *calque*. Follow the terminology source order in the rules file — if unsure, mark `?`.
4. Write/update the file using the format below, sorted by category then alphabetically. The first two column headers are the source and target codes from `project.json`, in capitals (e.g. `FR`, `CA`).

## Format

```markdown
# Glossary — <project> → <target language>

Status: ✅ decided · 🟡 proposed · ❓ needs translator decision

## Characters
| <SRC> | <TGT> | Status | Strategy | Notes (first occurrence, context) |
|-------|-------|--------|----------|-----------------------------------|

## Places
...
## Setting & technical
...
## Cultural references
...
## Recurring expressions
...
```

New entries are always 🟡 or ❓; only the user promotes to ✅.

## Report

End with a short summary: number of terms added per category, and the list of ❓ items that need the user's decision.
