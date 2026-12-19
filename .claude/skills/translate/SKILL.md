---
name: translate
description: Translate a project chunk by chunk (~4000 characters) with the translator agent, which sees only the rules, style.md, brief and glossary. One chunk per call. Use after /brief and /glossary.
argument-hint: <project> [chunk NN | next | assemble]
---

# Translate

Arguments: `$ARGUMENTS` = `<project>` then optionally `NN`, `next` (default) or `assemble`. If no project is given, list `projects/` and ask.

## Steps

1. **Check readiness.** `projects/<project>/brief.md` and `glossary.md` must exist. If the glossary has 🟡 or ❓ entries, list them and ask whether to go ahead anyway.
2. **Chunks.** If `projects/<project>/chunks/manifest.json` doesn't exist, run `python3 scripts/chunks.py split <project>` and show the list. Never re-split once any `NN.ca.txt` exists (it would shift the chunk numbers).
3. **Pick the chunk.** `python3 scripts/chunks.py status <project>`. `next` = the first chunk without `.ca.txt`. For an explicit `NN` that is already translated, confirm before redoing it (the file will be overwritten).
4. **Translate.** Start the `translator` agent with the prompt `project: <project>, chunk: NN`, and nothing else: don't add context from this conversation, the agent must work only from its files. Do one chunk per call.
5. **Report.** When it finishes, give the user: the chunk and range, a pointer to `projects/<project>/chunks/NN.ca.txt`, and the agent's new terms and doubts as it reported them. Don't paste the translation unless asked. Offer to add the new terms to the glossary as 🟡 (with the translator's OK), then stop: the next chunk waits for the user. When the user approves the chunk, propose a commit; commit only on their explicit OK.
6. **Assemble** (when asked, or after the last chunk): `python3 scripts/chunks.py assemble <project>` → `projects/<project>/translation/<source file>`.

A `NN.ca.txt` the user has revised by hand takes precedence: never rerun its chunk without their OK.
