---
name: glossary
description: Build or update the FR→CA translation glossary (projects/<project>/glossary.md) for a literary translation project — names, places, setting-specific and technical terms, cultural references, recurring expressions. Use before translating or when new terms appear.
argument-hint: <project>
---

# Glossary

Target: `projects/$ARGUMENTS/glossary.md` (ask for the project if `$ARGUMENTS` is empty; list `projects/`).

## Steps

1. Read `catalan-rules.md`, then `brief.md` and `style.md` (Catalan precedents section) if they exist. Only terms that occur in this project's `source/` go into the glossary. Read the existing glossary if any — **never overwrite a decided entry**; only add or flag.
2. Read the full text of `source/` in one pass (no chunking). Collect candidates that recur or that must be rendered the same way every time:
   - **Characters**: names, nicknames, titles, forms of address.
   - **Places**: real and invented.
   - **Setting**: technical, professional, historical, regional or invented vocabulary specific to the story's world.
   - **Cultural references**: institutions, food, customs, idioms, quotations, brands — anything with a French-specific load.
   - **Recurring expressions**: leitmotifs, catchphrases, symbolic words the author repeats on purpose.
   Skip ordinary vocabulary with no consistency risk.
3. For each term propose a Catalan rendering with a strategy: *keep* (proper nouns, usually), *translate*, *adapt*, or *calque*. Follow the terminology source order in `catalan-rules.md` — if unsure, mark `?`.
4. Write/update the file using the format below, sorted by category then alphabetically.

## Format

```markdown
# Glossary — <project>

Status: ✅ decided · 🟡 proposed · ❓ needs translator decision

## Characters
| FR | CA | Status | Strategy | Notes (first occurrence, context) |
|----|----|--------|----------|-----------------------------------|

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
