---
name: setup
description: Set up a new author, a new project (its source text and source language) or a new target language for a project (language, variety, binding rules file). Asks the user for every decision and writes nothing without their OK. Use first for anything new; the other skills run it when their setup is missing.
argument-hint: <author> | <author>/<project> | <author>/<project> <target language>
---

# Setup

Arguments, by mode:
- `<author>` → **author setup**.
- `<author>/<project>` → **project setup**.
- `<author>/<project> <target>` → **target setup**.

If `$ARGUMENTS` is empty, ask what the user wants to set up and list `authors/` and `authors/*/projects/`. If a name without `/` could be either an author or a project, ask which. `A` = `authors/<author>`, `P` = `A/projects/<project>`, `T` = `P/<target>`. Names and codes follow `CLAUDE.md` › Languages.

Each mode first checks the one before it: project setup runs author setup if `A/` is missing, and target setup runs project setup if `P/project.json` is missing. Skip any step that is already done, and say so. Ask before writing anything; show the user each file you write. Never guess a language or a rule.

## Author setup

1. Agree on the folder name with the user: their name in ASCII kebab-case (accents dropped: "Małgorzata Wójcik" → `malgorzata-wojcik`).
2. Create `A/projects/`.
3. Ask whether they have other works, or existing translations of them. For each language, create `A/reference-works/<language>/` and put the texts there. Convert anything that isn't UTF-8 `.txt` or `.md` (see `CLAUDE.md` › Principles), and ask which folder holds the originals.
4. If there are reference works, suggest `/author-profile <author>`. If there are none, say that the author has no `style.md` and the briefs will rely on the source text alone.

## Project setup

1. Agree on the project folder name with the user (ASCII kebab-case, usually from the title) and create `P/source/`.
2. Put the source text in `P/source/`, converted to UTF-8 `.txt` if needed. Check the format the chunk script expects: one paragraph per line, a blank line between sections, the title and author on their own lines at the top. Tell the user how many sections and paragraphs you see, and point out anything that looks wrong (hard-wrapped lines, missing section breaks). Fix the format only with their OK; never change the wording.
3. Read the start of the text and propose the source language you detect. If the author's other projects use the same language, say so. Confirm the language name and its code with the user.
4. Write `P/project.json` with the source language and an empty `targets` list:

   ```json
   {
    "source": {"language": "Polish", "code": "pl"},
    "targets": []
   }
   ```

5. Suggest the next step: `/brief <author>/<project>` (general brief), then `/setup <author>/<project> <target>` for each target language.

## Target setup

1. **Target language.** Map the name the user gave to its English folder form (`deutsch` → `german`) and confirm it with them, with its code. Ask which variety if it matters (e.g. European or Brazilian Portuguese, Swiss or German standard German); a variety can change the name and code (`brazilian-portuguese`, `pt-br`).
2. **Register the target.** Add `{"language": "<Name>", "code": "<code>"}` to `targets` in `P/project.json` and create `T/`.
3. **Rules file.** If `A/<target>-rules.md` doesn't exist, tell the user and offer to draft it with them. For the structure, use the author's other rules files if any, or another author's file for the same language if the user wants; otherwise use the list below. Never copy another file's decisions. Draft:
   - the standard or variety and its norm authority;
   - narrative tense (and aspect) mappings from the source language;
   - register and idiom (calques, colloquial level, narration vs character voice);
   - dialogue punctuation and quotation marks;
   - forms of address;
   - the order of terminology sources.

   Propose a default for each and ask the user to settle the open ones. Write the file only with their OK; it is binding from then on.
4. **New source language.** If the rules file exists but has no section for this project's source language, propose one to the user. Sections that depend on the source language are headed "— from <language>" (e.g. "Verb tenses — from French").
5. Suggest the next step: `/brief <author>/<project> <target>` (target brief).

Once a target has translated chunks, never change the codes in `project.json` or re-split the source: the chunk files of every target depend on them.

## Report

End with what was created or changed (paths), what was skipped because it already existed, and the next command to run.
