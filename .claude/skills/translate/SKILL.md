---
name: translate
description: Translate a project into one of its target languages, chunk by chunk (~4000 characters), with the translator agent, which sees only the languages, the target-language rules, style.md, the briefs and the target glossary. One chunk per call. Any language pair. Use after /brief and /glossary.
argument-hint: <author>/<project> [<target language>] [NN | next | assemble]
---

# Translate

Arguments: `$ARGUMENTS` = `<author>/<project>`, then the target language name (English, lowercase, hyphens: e.g. `catalan`; see Languages in `CLAUDE.md`; can be left out when the project has one target), then optionally `NN`, `next` (default) or `assemble`. A bare `<project>` is fine when only one author has a project of that name. If no project is given, list `authors/*/projects/` and ask.

Below, `A` = `authors/<author>`, `P` = `A/projects/<project>`, `T` = `P/<target>`, `REF` = `<author>/<project>`, and `<tgt>` is the target's code in `P/project.json`.

## Steps

1. **Check readiness.** The target must be in `P/project.json` and `A/<target>-rules.md` must exist (otherwise run `/setup <author>/<project> <target>` first). `P/brief.md`, `T/brief.md` and `T/glossary.md` must exist. If the glossary has 🟡 or ❓ entries, list them and ask whether to go ahead anyway.
2. **Chunks.** Source chunks are shared by all targets. If `P/source/chunks/manifest.json` doesn't exist, run `python3 scripts/chunks.py split REF` and show the list. Never re-split once any target has a translated chunk (it would shift the chunk numbers).
3. **Title.** If a source file starts with a title (its first chunk has `"front": true` in the manifest; the title is its first `[front]` line) and the target in `P/project.json` has no `titles` entry for that file, ask the user before translating that chunk. Show the original title and ask whether to keep it or translate it; propose a translation and say whether it carries a pun, name or reference that may not survive. Record the answer, even "keep", in `project.json` with their OK: `"titles": {"<source file>": "<title>"}` in that target's entry. Don't ask when the source has no title.
4. **Pick the chunk.** `python3 scripts/chunks.py status REF <target>`. `next` = the first chunk without a translation. For an explicit `NN` that is already translated, confirm before redoing it (the file will be overwritten).
5. **Translate.** Start the `translator` agent with the prompt `author: <author>, project: <project>, target: <target>, chunk: NN`, and nothing else: don't add context from this conversation, the agent must work only from its files. Do one chunk per call.
6. **Report.** When it finishes, give the user: the chunk and range, a pointer to `T/chunks/NN.<tgt>.txt`, and the agent's new terms and doubts as it reported them. Don't paste the translation unless asked. Offer to add the new terms to the glossary as 🟡 (with the translator's OK), then stop: the next chunk waits for the user. When the user approves the chunk, propose a commit; commit only on their explicit OK.
7. **Assemble** (when asked, or after the last chunk): `python3 scripts/chunks.py assemble REF <target>` → `T/translation/<title>.<ext>`, named after the recorded title (or the source file name if there is none). If the title changed since an earlier assembly, the old file stays: offer to delete it.

A translated chunk the user has revised by hand takes precedence: never rerun its chunk without their OK.
