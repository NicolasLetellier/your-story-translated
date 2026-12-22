---
name: brief
description: Analyse a literary source text and write its translation brief. Without a target, writes the general, target-language-agnostic brief authors/<author>/projects/<project>/brief.md (plot arc, emotional shifts, narrative voice, character registers, style, cultural load, risks). With a target language, writes the short target brief <project>/<target>/brief.md (address, fixed renderings, target-specific risks, rule exceptions). Use at the start of a project, and once for each new target language.
argument-hint: <author>/<project> [<target language>]
---

# Brief

Arguments: `$ARGUMENTS` = `<author>/<project>`, then optionally a target language name (English, lowercase, hyphens: e.g. `catalan`, `brazilian-portuguese`; see Languages in `CLAUDE.md`). A bare `<project>` is fine when only one author has it; if empty, list `authors/*/projects/` and ask. `A` = `authors/<author>`, `P` = `A/projects/<project>`, `T` = `P/<target>`.

- No target → **general brief**, `P/brief.md`.
- A target → **target brief**, `T/brief.md`. The general brief must exist first; if it doesn't, write it first.

## Setup

- General brief: if `P/project.json` is missing, run `/setup <author>/<project>` first.
- Target brief: if the target isn't in `P/project.json` or `A/<target>-rules.md` is missing, run `/setup <author>/<project> <target>` first.

Don't analyse before setup is done.

## General brief

The general brief holds everything that is true whatever the target language. Write it in terms of the source text: describe what a feature does (e.g. "« elle » covers both the photo and the grandmother"), not how to render it in one language. Renderings, forms of address in a given language, and target-specific risks go in the target brief.

1. Read `P/project.json` and `A/style.md` if it exists. Use `style.md` only as a lens for style; never assume its themes, genre or tone apply to this book — every claim in the brief must come from the source.
2. Read the full source text in `P/source/` (the text files, not `source/chunks/`) in one pass, so the analysis sees the work as a whole (arc, echoes, evolutions). No chunking at this stage. Do not translate.
3. Write `P/brief.md` using the structure below. Be concrete: cite short source quotes with location (file/chapter/paragraph) as evidence. Keep it to what affects translation decisions — no literary criticism for its own sake.
4. If `P/brief.md` exists, update it and keep any section the user has edited by hand (ask if unsure).

```markdown
# Brief — <project>

Source: <file> (<source language>). Target-specific decisions are in each target folder's `brief.md`.

## Overview
Author, genre, period/setting, length, one-paragraph synopsis.

## Narrative voice
Person, tense, focalisation, narrator's distance; shifts if any.

### Voice map
Where the narration is neutral and where a character's voice takes over, so that each target can apply its rules on narration vs character voice:
- **Stretches**: which passages are neutral narration (action, description), which are a character's free indirect discourse (and whose), and which are dialogue, with locations. In close focalisation, say which sentences tip into the character's voice.
- **Signals** that mark the switch in this text (questions, exclamations, « se dit-il »-type tags, "Yes," / "No," self-corrections, colloquial words in narration), with examples.
- **What colours each voice**, from the source only: age, trade, origin, relationship to a place or a thing. Example: "has lived by the sea all his life, but is not a sailor". Don't decide renderings here.
- **Words that occur in both narration and a character's voice** and may need different renderings in some languages, with locations for each use.

## Plot arc
Main movements/sections with their location in the text (one line each).

## Emotional map
How tone and tension evolve across sections; key turning points to handle with care.

## Characters & register
| Character | Role | Register / idiolect | Address (in the source) |
Describe each relationship's form of address in the source and when it changes.

## Style
Sentence rhythm, syntax habits, lexical level, figures, repetitions, humour, irony, dialogue conventions — what must survive in any translation (and what must not be inflated).
If `style.md` exists, do not repeat it: note only where this book **deviates** from the author's usual style (these deviations are deliberate and must not be smoothed out).

## Cultural & intertextual load
References, idioms, wordplay, dialect or slang, and a suggested strategy per type (keep / adapt / note).

## Translation risks
Passages or features most likely to go wrong in any language (ambiguities, echoes, withheld information, tense or pronoun traps), with location.
```

## Target brief

The target brief is short: only what this target language needs on top of the general brief.

1. Read `P/project.json`, `A/<target>-rules.md`, `A/style.md` if it exists (precedents and implications for this target language) and `P/brief.md`.
2. Read the full source text in `P/source/` (not `source/chunks/`) in one pass.
3. Write `T/brief.md` with the structure below. Don't repeat the general brief; refer to its § locations.
4. If `T/brief.md` exists, update it and keep any section the user has edited by hand.

```markdown
# Target brief — <project> → <target language>

Precedence: `glossary.md` > this file > `../brief.md` > `style.md`.

## Forms of address
| Character | Address (source → target) |
Propose the target-language treatment per relationship (using the forms the rules file lists) and when it changes.

## Fixed renderings
Kinship words, nicknames, leitmotif words and echoes from the general brief that need one fixed target rendering. Record them in the glossary too.

## Narration vs character voice
Apply the rules file's narration/voice principle to the general brief's voice map: for each word it lists, give the neutral rendering for narration and the character-voice rendering, with the § where each applies, and settle the borderline sentences it flags. Record the pairs in the glossary too. Write "None needed" if the language makes no such distinction here.

## Translation risks (<target language>)
How the general brief's risks play out in this language (e.g. tense choices, grammatical gender, pronouns that keep or break an ambiguity), plus risks that only exist in this language, with location.

## Exceptions to <target>-rules
Any exception this book needs, or "None needed".
```

## Report

End with a 3–5 line summary and any open questions for the user (e.g. address choices, dialect handling).
