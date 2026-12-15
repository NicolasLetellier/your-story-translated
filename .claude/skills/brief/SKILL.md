---
name: brief
description: Analyse a French literary source text and write projects/<project>/brief.md — the global context translators need (plot arc, emotional shifts, narrative voice, character registers, style, cultural load). Use at the start of a translation project.
argument-hint: <project>
---

# Brief

Target: `projects/$ARGUMENTS/brief.md` (ask for the project if `$ARGUMENTS` is empty; list `projects/`).

## Steps

1. Read `catalan-rules.md` and `style.md` (root): general Catalan decisions and the author's general profile. Use `style.md` only as a lens for style; never assume its themes, genre or tone apply to this book — every claim in the brief must come from the source.
2. Read the full text of `source/` in one pass, so the analysis sees the work as a whole (arc, echoes, evolutions). No chunking at this stage. Do not translate.
3. Write `brief.md` using the structure below. Be concrete: cite short French quotes with location (file/chapter/paragraph) as evidence. Keep it to what affects translation decisions — no literary criticism for its own sake.
4. If `brief.md` exists, update it and keep any section the user has edited by hand (ask if unsure).

## Structure

```markdown
# Brief — <project>

## Overview
Author, genre, period/setting, length, one-paragraph synopsis.

## Narrative voice
Person, tense, focalisation, narrator's distance; shifts if any.

## Plot arc
Main movements/sections with their location in the text (one line each).

## Emotional map
How tone and tension evolve across sections; key turning points to handle with care.

## Characters & register
| Character | Role | Register / idiolect | Address (FR → CA) |
For address, propose the Catalan treatment per relationship (tu / vostè / vós) and when it changes.
If this book needs an exception to `catalan-rules.md`, propose it in a final `## Exceptions to catalan-rules` section.

## Style
Sentence rhythm, syntax habits, lexical level, figures, repetitions, humour, irony, dialogue conventions — what must survive in Catalan (and what must not be inflated).
If `style.md` exists, do not repeat it: note only where this book **deviates** from the author's usual style (these deviations are deliberate and must not be smoothed out).

## Cultural & intertextual load
References, idioms, wordplay, dialect or slang, and a suggested strategy per type (keep / adapt / note).

## Translation risks
Short list of passages or features most likely to go wrong, with location.
```

## Report

End with a 3–5 line summary and any open questions for the user (e.g. address choices, dialect handling).
