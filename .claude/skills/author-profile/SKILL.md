---
name: author-profile
description: Analyse the author's other works in works/ and write the root style.md — a reusable profile of the author's voice, tone and style, plus precedents from existing Catalan translations. Use once at setup and whenever works are added.
---

# Author profile

Input: `works/fr/` (author's French texts) and `works/ca/` (existing Catalan translations, if any).
Output: `style.md` at the repo root.

## Steps

1. Read `catalan-rules.md`, then all texts in `works/` in one pass. They are context only: do not translate, do not summarize plots beyond what illustrates style.
2. Identify what is **constant** across the works (the author's signature), and note what varies by work or period. Separate *how* the author writes (voice, syntax, devices) from *what* the works are about (genre, setting, themes): content shared by the sample is a coincidence until proven otherwise. Mark content-bound observations *(sample-specific)* and keep translation rules free of them.
3. If `works/ca/` has translations, compare them with their originals: how the voice was rendered, names/terms established, solutions worth keeping or avoiding.
4. Write `style.md` with the structure below. Back every claim with short quotes (work, location). If `style.md` exists, update it and keep sections the user edited by hand (ask if unsure).

## Structure

```markdown
# Author profile — <author>

Works analysed: <list, FR and CA>

## Voice
Narrative stance, distance, typical narrators, attitude to the reader.

## Syntax & rhythm
Sentence length, punctuation habits, paragraphing, cadence.

## Lexicon
Register, preferred fields, rare/archaic/regional words, what the author avoids.

## Figures & devices
Imagery, repetition, irony, humour, wordplay, dialogue handling.

## Recurring themes & motifs
Only those that recur across works and affect word choice.

## Variations
How the style shifts between works or periods.

## Catalan precedents
Established renderings (names, recurring terms, expressions) and how earlier translators handled the voice — with an assessment (keep / avoid).

## Translation implications
5–10 bullet rules derived from the above for rendering this author in Catalan. Author-specific only: don't repeat `catalan-rules.md`; propose new general language rules to the user for that file instead.
```

## Report

Short summary and any open questions (e.g. conflicting precedents).
