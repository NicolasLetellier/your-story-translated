# Literary translation FR → CA

AI-assisted literary translation from French into Catalan, all works by a single author. The user (translator) does the final stylistic pass; Claude's job is a semantically faithful, cohesive translation that keeps information and style entangled in a single pass — no "literal draft then polish".

## Layout

```
catalan-rules.md binding Catalan language decisions (standard, tenses, register, terminology)
style.md         author profile (voice, style, Catalan precedents) — /author-profile
works/fr/        other works by the author (reference only)
works/ca/        existing Catalan translations of the author (reference only)
projects/<project>/
  source/        original French text to translate (read-only)
  brief.md       story context for this book — /brief
  glossary.md    term decisions for this book — /glossary
  chunks/        NN.fr.txt (~4000-char source chunks), NN.ca.txt (their translation) — /translate
  translation/   assembled Catalan text
scripts/chunks.py  split / status / assemble chunks
.claude/agents/translator.md  one-chunk translator (reads only rules, style, brief, glossary)
```

Order: `/author-profile` (once, and when works are added) → `/brief <project>` → `/glossary <project>` → `/translate <project>` (one chunk per call).

## Principles

- Never modify files in `source/` or `works/`.
- Git: commit only when the user explicitly asks. When they approve a translated chunk, propose a commit and wait. Ask about commits separately from questions about the text, and never commit glossary or status changes unasked.
- Text files only: `source/` and `works/` hold UTF-8 `.txt` or `.md`. Convert anything else (RTF, DOCX, ODT…) on arrival — e.g. `textutil -convert txt -encoding UTF-8 <file>` — check the result is complete, then delete the original only with the user's OK.
- Precedence: `glossary.md` > `brief.md` > `style.md`; `catalan-rules.md` applies throughout unless a brief records an exception.
- No added verbosity: do not expand, explain, or embellish what the original doesn't.
- Cultural references: adapt only when meaning would be lost; otherwise keep and note.
- Analysis (`/author-profile`, `/brief`, `/glossary`): read the full text in one pass. Translation: work in chunks (~4000 characters).
- Catalan: `catalan-rules.md` is binding for all projects; add new general language decisions there, not elsewhere.
- Write analysis files in English unless the user asks otherwise; terms and examples stay in FR/CA.

## Reference works

- `works/` is context only: never translate it, never present its content as part of the source.
- Precedence for voice: project `brief.md` (this book's deviations) > `style.md` (author's general style).
- `style.md` describes *how* the author writes, from a limited sample. Never infer a project's themes, genre, setting, tone or vocabulary from it, or from what is prevalent in `works/`: those come from the source text only. Apply a `style.md` rule only when the source shows the feature.
- Characters, places or terms shared with other works: reuse the Catalan precedent from `works/ca/` unless the glossary records a deliberate change.
- Use existing Catalan translations as precedent for terms and solutions, not as text to copy: never reuse their sentences wholesale.
- Do not import plot facts from other works into a project unless the source itself refers to them.
- Files the user has edited by hand (`style.md`, `brief.md`, `glossary.md`) take precedence over regenerated content: update, don't overwrite.
