# Lillemer in Catalan: is the translation reproducible?

We translated the same French story into Catalan twice, from scratch, with the same method. This document compares the two results.

- **Run 1**: 19–21 December 2026 (final text in git commit `09d192d`)
- **Run 2**: 22–23 December 2026 (final text in commit `e57713c`)

For each run we compared two versions: the **AI draft**, before any human correction, and the **final text**, after the translator's review.

## In short

- **The method is largely reproducible.** The two AI drafts share about 90% of their wording. They have the same structure and tell the same story.
- **It does not give the same text twice.** About half of the sentences are identical. Most of the others differ by a synonym or by word order.
- **The translator's choices are reproducible too.** Several corrections made in run 1 were made again in run 2, sometimes word for word.
- **Fidelity looks good, but two similar drafts do not prove it.** Both drafts also contained some of the same mistakes. Human review is still needed.

## The numbers

The story has 128 paragraphs (without title and author) and about 395 sentences.

**AI draft 1 compared with AI draft 2**
- Wording in common: **90%** (between 87% and 92% depending on the chunk)
- Identical sentences: **203 of 395** (51%)
- Identical paragraphs: **39 of 128** (30%)
- Paragraphs with less than 75% in common: **8 of 128**, mostly short ones

**Final text 1 compared with final text 2**
- Wording in common: **90%**
- Identical sentences: **194 of 395** (49%)

**Changes made during the review**
- Run 1: 25 paragraphs changed, about 98% of the wording kept
- Run 2: 33 paragraphs changed, about 98% of the wording kept
- 13 paragraphs were changed in both runs

The review did not bring the two texts closer overall: some corrections converged, others went in new directions.

## What stayed the same

- **Structure**: same paragraphs, same number of sentences, questions, exclamations and ellipses in both drafts, and the same as in the French.
- **Tenses and forms of address**: «va + infinitive» for the story, «tu» between Simon and Nellie.
- **Key words**: «pujar» for the rising water, «preparat», «adaptar-se», «sobreviure», «controlar».
- **Most technical terms**: «colomar», «plenamar», «marees vives», «bot d'orsa», «maletí», «mesuraments», and even the invented word «ecoprocedents».
- **The strongest short lines**: «La seva àvia.», «Més de tres metres d'aigua. En plena nit.», «Havia sobreviscut, però no havia servit de res.»

These are mostly the things fixed by the rules, the briefs or the glossary.

## What changed

**1. Synonyms and word order (most differences).** The meaning is the same.
- «El vent havia amainat» / «El vent havia afluixat»
- «potser vint minuts» / «vint minuts potser»
- «va començar a» / «es va posar a»

**2. Different decisions in the glossary or briefs.** Each run applied its own choice consistently.
- « cockpit »: «bany» / «banyera»
- « se dit Simon »: «va pensar Simon» / «es va dir Simon»
- « le taquina »: «el va picar» / «el va punxar»
- « la mer » in Simon's thoughts: «el mar» / «la mar». The rule already existed in run 1, but the draft did not follow it everywhere. In run 2 the brief listed the exact paragraphs, and the draft followed it.

**3. A real difference of interpretation (rare).** The clearest case is the photo (§11.3): « elle paraissait presque sourire ». Is it the photo or the grandmother who smiles?
- Run 1 kept the doubt: «Avui semblava gairebé que somreia».
- Run 2 makes it the woman: «Avui, ella semblava gairebé somriure». The author had confirmed this reading in the meantime, and it was written in the brief.

## The human side

In run 2, the review came back to many of the solutions of run 1, although the AI had proposed something else:
- «pissarra negra» (instead of «esquist negre»)
- «bigues esfondrades» (instead of «embigats esfondrats»)
- «agafant-me al marc» / «aferrant-me al marc» (instead of «batent»)
- «tragèdia» (instead of «drama»)
- «Demano al cel que…» (instead of «Prego perquè…»)
- «La foto va sortir volant amb el vent»: the two AI drafts had the same sentence, «La foto se la va endur el vent», and it was changed to the same new one both times.

So part of the final text comes from a stable personal taste, not from the AI.

The opposite also happened. «al cap i a la fi» (§3.8) was in both drafts: it was kept in run 1 and replaced in run 2.

## What this says about fidelity

**Good signs**
- Reading the two texts side by side with the French, we found no missing or invented sentence in either one.
- The numbers in the story (ages, distances, years, people) are all there in both.
- No inflation: both translations are 6–7% shorter than the French, in characters.
- When the two drafts differ, they nearly always say the same thing in other words. The French was understood the same way twice.

**Limits**
- **Agreement is not proof.** Both drafts had the same phrases copied too closely from French: «els joves, ells», «és una mica el que vaig fer», «un bon minut». Both also wrote «néta», a spelling dropped by the 2016 reform. Two runs of similar AI models can make the same mistake twice.
- **Comparing helps to find errors.** Run 1 has «el va animar» (§10.3) where the person encouraged is Nellie, so it should be «la va animar». Run 2 has it right.
- **Corrections can introduce errors too.** The final text of run 1 has some slips that were not in its draft: «més serió» (§10.11), «No puc imaginar de com devia ser» (§8.14), «per d'amunt de la riba» (§5.4).
- This comparison measures consistency. Only a careful reader of both languages can judge style and nuance.

**Two corrections made thanks to this comparison**

The current text now uses the wording of run 1 in two places (after commit `e57713c`, so the numbers above don't include them):
- §5.9: « depuis **plus de** soixante ans » had become «durant aquests seixanta anys» during the review, and "more than" was lost. It is now «en més de seixanta anys».
- §8.10: «agafar pànic» is now «entrar en pànic».

## How far can we trust this test?

It is a realistic test, but not a laboratory one. Between the two runs, several things changed:

- **The setup**: the skills were made language-neutral, and the briefs and glossary were written again from zero. The new brief also maps which sentences are narration and which are Simon's voice.
- **The AI model**: Claude Opus 5.5 for all of run 1 and for chunk 01 of run 2, Claude Opus 5.6 for chunks 02–07 of run 2.
- **The rules file was kept and improved** after run 1. It even quotes a few short phrases from this story as examples, such as «em va despertar el soroll». Run 2 was therefore not completely blind.

The AI translator itself never opened the first translation: the session logs show that it only read the files it is supposed to read.

We cannot say which change caused which difference. But the result stayed close despite all of them, so **making the skills language-neutral did not visibly damage the translation**. And this is one story, one language pair and two runs: an encouraging sign, not a general proof.

## What to keep in mind for the next translations

1. **What is written down is what gets reproduced.** If a word or an interpretation matters, put it in the glossary or the brief, with the exact paragraph.
2. **Leave the rest free.** Differences in synonyms are normal and do no harm.
3. **Write lasting personal preferences in the rules file**, if they apply beyond this story, so they don't have to be corrected again.
4. **Look for French-sounding phrases during the review.** That is where the AI repeats its mistakes.
5. **Reread the final text after the corrections**, to catch small slips.

## How we measured

- The AI drafts were recovered from the local Claude Code session logs. They are not in git. The final texts are in the two commits above.
- "Wording in common" is the share of words that appear in the same order in both versions of a paragraph, added up over the whole text. Punctuation and capitals are ignored. It measures similarity, not quality.
- The French source is exactly the same in both runs.
- The analysis was done by Claude, which also produced the translations. A human check of the conclusions is welcome.
