---
name: author-profile
description: Analyse an author's other works in authors/<author>/reference-works/ and write authors/<author>/style.md — a reusable, language-neutral profile of the author's voice, tone and style, plus precedents from existing translations into any language. Use once per author at setup and whenever works are added.
argument-hint: <author>
---

# Author profile

Arguments: `$ARGUMENTS` = `<author>` (folder name under `authors/`; if empty and there is only one author, use it, otherwise list `authors/` and ask; if the folder doesn't exist, run `/setup <author>` first). `A` = `authors/<author>`.

Input: `A/reference-works/<language>/`, one folder per language, named as in `CLAUDE.md` › Languages (e.g. `french/`, `catalan/`): the author's own texts in the language they write in, and existing translations of those texts in other folders, if any.
Output: `A/style.md`.

## Steps

1. List `A/reference-works/`. If it has no texts, tell the user and stop: there is nothing to profile, and the other skills work without `style.md`. If it's unclear which folder holds the originals and which hold translations, ask the user. For each language with translations, read `A/<language>-rules.md` if it exists.
2. Read all texts in `A/reference-works/` in one pass. They are context only: do not translate, do not summarize plots beyond what illustrates style.
3. Identify what is **constant** across the works (the author's signature), and note what varies by work or period. Separate *how* the author writes (voice, syntax, devices) from *what* the works are about (genre, setting, themes): content shared by the sample is a coincidence until proven otherwise. Mark content-bound observations *(sample-specific)* and keep translation rules free of them.
4. For each language with translations, compare them with their originals: how the voice was rendered, names/terms established, solutions worth keeping or avoiding.
5. Write `A/style.md` with the structure below. Back every claim with short quotes (work, location). If `A/style.md` exists, update it and keep sections the user edited by hand (ask if unsure).

## Structure

```markdown
# Author profile — <author>

Writes in: <language>. Works analysed: <list, originals and translations>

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

## <Language> precedents
One section per target language with existing translations: established renderings (names, recurring terms, expressions) and how earlier translators handled the voice — with an assessment (keep / avoid). Write "None yet" if there are none.

## Translation implications
5–10 bullet rules derived from the above for rendering this author in any language. Author-specific only: don't repeat an `A/<language>-rules.md` file. A rule that only makes sense for one target language goes in a `### Into <language>` subsection. Propose new general language rules to the user for that rules file instead.
```

## Report

Short summary and any open questions (e.g. conflicting precedents).
