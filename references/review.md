# Review rules (shared by every format)

A fresh reader checks the finished draft once before it is saved. The writer is blind to its own habits, so a subagent does the review. It sees only the files listed below, never the research or the writing conversation.

## 1. How it runs

- The draft is the `script.md` written in step 5. The subagent reads it where it is, and every fix goes into the same file. If the approved outline is a file (edutainment saves `outline.md`), give its path. If it exists only in the chat, paste it into the brief.
- Start one subagent on the same model as this chat (do not set a `model`). The brief gives the goal (review the draft against the checklist in section 2), the file paths and the result wanted (section 4). Give paths, not pasted text.
- The subagent reads: the draft, the approved outline, the format's whole script template (with its Checklist), the format's `guide.md` (its own checks and its Never-do list), the format's voice profile and `references/writing-rules.md`. For group C it also reads earlier scripts.
- It only reads. It does not rewrite the script, add facts, search the web or open the dossiers. Facts come from the research and are not rechecked here.

## 2. Checklist

Every FAIL and every suggestion needs a quoted passage from the draft (or the section heading, for a missing or misplaced section) and one specific fix. No quote, no verdict. A check the text cannot answer is left out, not marked.

**A. Format** (the kit decides, the reviewer adds no rule of its own)

1. Every section the template requires is present, in the template's order, with nothing extra except what the format allows.
2. Each section does its own job. A hook that starts explaining, or an ending that does the hook's work, fails.
3. Every line of the template's Checklist holds.
4. Every check of the format's own skill holds, and no item of its Never-do list is broken.
5. The output mode holds. For a Mode B format: no brackets, notes, timestamps or markers, except what the format's own Never-do list allows.
6. The length is within the target for the language (`writing-rules.md`, Length), unless the format sets its own.

**B. Depth and repetition**

1. Specific, not generic (the swap test): a sentence that stays just as true when the topic is swapped for another topic ("this was a very important moment") fails.
2. Claims carry depth: every main claim has a concrete number, a named example, a named source or an explained mechanism (the "why" or the "how"). A paragraph of pure assertion fails.
3. Each section adds something new. A section that only restates, sums up or rephrases an earlier one is padding.
4. No repeated point: the same idea in different words, repeated sentence openings, repeated transition phrases, repeated examples. A recap passes only where the template has one.
5. The promise is kept: what the hook promised is delivered, with enough depth to be worth the runtime.

**C. Wording against earlier scripts**

Compare with the five most recently changed folders of the video folder, skipping this run's own. Read the first and last 300 words of each `script.md`, and grep the rest for phrases the draft repeats. With no earlier script, skip this group and say so.

1. The opening lines, the lines that end a section and the closing lines are not copied or reused from an earlier script.
2. The same anecdote, example or signature phrase is not told the same way as in an earlier script.

The skeleton is never compared, because formats share their skeleton on purpose.

**D. Voice and read-aloud**

1. The voice matches the format's voice profile. Quote each sentence that sounds off.
2. No item of the AI-sounding list in `writing-rules.md` for the script's language, and no run of 3 or more very short sentences about one idea.
3. Clear in one hearing. Flag a sentence only when a listener could not say who did what after hearing it once: the subject changes without being named, a clause sits inside another clause, or the main point comes after a long run-up. Also flag a term or name the viewer may not know that is not explained where it first appears. The fix keeps the voice profile's rhythm: split at the weakest joint into two sentences joined by a connecting word, move the point earlier, or add a short explanation. Never turn a sentence into a run of short fragments, and never flag a sentence just for being long.
4. Smooth when spoken. Read as a narrator would and flag where the voice would stumble: a pronoun whose referent is unclear or far back, the same word twice within a sentence or two, a long sentence with no natural place to breathe, a word order that only works on paper. Quote it and give a smoother version that keeps the voice profile's rhythm (no run of short fragments). This is a reading of the text, not audio, so the user listening to the voice output stays the final test.
5. Active voice, as `retention.md` defines it. Quote each passive that names its doer, or hides a doer who matters to the story, and give the active sentence. Do not flag a passive whose doer is unknown or does not matter, or the Vietnamese "bị" and "được" with no doer named. If passives are a habit across the script, say so once and quote the clearest examples.

**E. Suggestions** (not scored, so they never turn a PASS into a FAIL)

1. Cuts: a passage that moves nothing, because it does not advance the story or the item, answer an open loop or give the viewer anything to use. Quote it, say what it costs to keep (words, and where the pace drops) and propose the cut. A section the template requires is never proposed for a cut.
2. Comments: a place where one judgment or connection from the narrator would make the script more its own. It rests on material already in the script, takes one or two sentences, and is worded as the narrator's reading ("perhaps", "it looks like"), never as fact or as a lecture. Never propose a personal experience, a biography or a feeling the writer cannot have, or anything the format forbids. Where only a human can add it (`Personal: yes` in Mode A), point to the spot and leave it to the Personalization section of `writing-rules.md`.

## 3. Not in the review

- CTA, mid-video CTA and product CTA: each format's template decides them.
- Hook length: the template decides it.
- Dates, numbers, names, quotes and legal outcomes: they come from the research and are not rechecked here.
- Google or other-video comparison, copyright, publishing history, YouTube policy risk, the title: the text cannot answer them. The user checks them before publishing.

## 4. The result the subagent returns

- One line per group: its name and the checks passed out of the total.
- One row per FAIL: the check (for example B2), where (heading and first words), the quoted passage, and the fix.
- Then the suggestions (group E), each with the quoted passage and the proposal.
- One line if a FAIL comes from the kit itself (the template and the voice profile disagree, or a rule cannot be met), saying which files.

## 5. The fix round

- Fix every FAIL in place, only at the quoted spots, using only material already in the dossiers. If the reviewer is wrong, or the user's brief asks for it that way, leave it and give the reason in the report.
- Apply a suggestion only if it keeps every section of the template and the length target (`writing-rules.md`, Length) and, for a comment, rests on the dossiers. Otherwise list it in the report for the user to decide.
- After the fixes, re-read the changed passages once for flow. No second full review.
- Exception: if the review found a missing, extra or misplaced section, run the review once more on the whole draft after fixing it. Two reviews at most.
- The review's marks never go into `script.md`, `sources.md` or `notes.md`. They go only in the report.
