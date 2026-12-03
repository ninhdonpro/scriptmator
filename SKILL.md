---
name: scriptmator
description: Scriptmator writes long-form video scripts with one shared process (research, retention, rough draft, check and review, save). Formats are packs dropped into formats/, found automatically. Use for "viết kịch bản", "write a video script".
---

# Scriptmator: long-form video scripts

## What this makes

Scriptmator writes long-form video scripts: spoken scripts from several minutes to hours long, in any format, with one shared process: research, retention rules, a rough draft, a check with an independent review, then saving. Everything that is the same for every format lives here once. A format is a pack in `formats/<key>/` that adds only its own script template, voice profile, samples and rules. Drop a new pack folder into `formats/` and the next run finds it, with no registry to edit (see `formats/README.md`).

Formats are called by key or alias, for example "format: <key>". When no format is named, the `default` format is used. Not for VSL or ads (use a VSL or ad skill).

## Files this skill uses

| File | What it is | Read at step |
|---|---|---|
| `formats/<key>/format.md` | One format pack's card: key, aliases, mode lock, paths to its script template, voice, samples and rules (`formats/README.md` explains the pack layout) | 2 |
| Local settings file (optional) | The user's own settings: video folder, default voice, research tools, extra formats (see "Local settings") | 1, 2 |
| `references/research.md` | Research time limit, no re-reading, tools, evidence, social pass, sensitive topics | 3 |
| `references/research-tools.md` | Which tool for each research job (TubeMator first, then backups), limits and what to do when a tool fails | 3 |
| `references/retention.md` | Retention targets and one technique for every format (active voice); the other techniques are in each format's own files | 5 |
| `references/writing-rules.md` | Spoken style, naming sources, output modes, AI-sounding writing, length, long scripts | 5 |
| `references/review.md` | The independent review: checklist, result format, fix round | 6 |

## Ask before starting

- **Required:** the topic (or title). The format is optional: if the user names none, use `default` and say so in the brief, so they can name another one.
- **Optional, with defaults:** length (default: what the format's script template suggests), language (default: the title's language), voice (default: the rule in step 2), research time limit (default: at most about 15 minutes per research agent), output mode (A or B; default A, unless the format's `format.md` locks it), `Personal: yes` (default no), fiction mode (default off, only when the user says so).
- Start as soon as you have the topic and the format. Do not ask for anything else.

## Steps

The same seven steps run for every format. Do not copy them into a format's own file.

1. **Brief.** Read the local settings file first, if there is one (see "Local settings"). State the format, language, length, voice, research time limit and mode in a few lines, then continue. Wait only if something was truly ambiguous.
2. **Resolve the format kit.** List the packs: every `formats/*/format.md`, plus the extra formats of the local settings file, if any. Match the requested format against each `key` and `aliases` (ignore case). A pack whose `format.md` is missing a required field, or whose files are missing, is skipped: say which pack and why in one line, and carry on with the others. If the user named a format and none matches, show the keys found and ask. If the user named none, take `default`. If no pack is installed at all (the `default` pack was deleted and no other was added), say so and tell the user to unzip a format pack into `formats/` (see `formats/README.md`). Open the matching pack's `format.md` and note its script template, samples, voice, mode lock and `guide.md` (the format's own rules). All paths in a pack are relative to the pack's folder. Read the format's whole script template now: it shows what the script needs, so research knows what to collect, and it is the structure for the outline. Pick the voice in this order: (1) a voice the user names for this run; (2) the voice in the format's `format.md`; (3) when a YouTube channel is named or clear from the request, that channel's voice profile (TubeMator, see `references/research-tools.md` section 7); (4) the default voice of the local settings file; (5) if there is none, ask the user for a voice profile or a sample of their writing. Script templates come from the format pack (use a TubeMator script template only when the user asks). Do not read the voice profile or the samples yet.
3. **Research.** Follow `references/research.md` (how to research: time limit, no page read twice, tools, evidence) together with the format's own research rules, if the format's `guide.md` lists any (what to hunt for). Output: dossiers with a source on every fact, the raw pages saved, the data gaps and the content gaps.
4. **Outline.** Fill the script template with the real material. It was read in step 2, so re-read it only if it is no longer in context. Every script gets an outline: show it and wait for the user's approval, whatever the length or the format. Do not start the rough draft before the outline is approved.
5. **Write the rough draft.** First load the whole format kit again, even the parts read earlier, so nothing is forgotten: the format's script template (the whole file), the voice profile, the samples and the format's extra rules (and every file they point to). Learn the rhythm from the samples, never copy their sentences or facts. Then apply `references/writing-rules.md` and aim for the targets and use the technique in `references/retention.md`. Load the kit once, before the first pass. Later passes work from memory, so do not reload it. Re-read it only if the conversation was reset or compacted and it is no longer in context, or if the tone drifts. Write long scripts in passes (see "Long scripts" in `writing-rules.md`). Write the draft straight into `<video folder>/<slug>/script.md` and add each pass to that file. The video folder is `video/` in the project unless the local settings name another one. On a first run, show the first part for feedback.
6. **Check and review (mandatory).** Do not research again. This step runs after every draft, including a draft the user has already approved: never skip it and never ask whether to run it. If the user asks to skip it, say it is mandatory and ask once before skipping. Start a fresh subagent that follows `references/review.md` on `script.md`. It checks the format, the depth, the wording against earlier scripts, the voice and how the script sounds when spoken. It returns each FAIL with a quote and a fix, and suggests cuts and comments. Then fix every FAIL in `script.md` in one round, as `references/review.md` section 5 says, and run the checks below as the last gate.
7. **Save and report.** Save, next to `script.md`, a `sources.md` with the links used and a "Chưa kiểm chứng" section for the items the dossiers label `[single source]` or `[disputed]` and any own-knowledge item that stayed in the script (this list lives only in `sources.md`, never in the script), and a `notes.md` with two sections: "Khoảng trống nội dung" (the "Content gaps" of the dossier, see `references/research.md` section 4) and "Video liên quan đề xuất" (3 to 5 ideas for next videos, built from those gaps and from what viewers asked, with a suggested order if they form a series). Do not write the ideas into TubeMator unless the user asks. Report in the user's chat language: the files, the length, what was left out and why, the review result (checks passed per group, what was fixed, what was left and why), the unverified items, the content gaps and the related video ideas in a few lines each. Suggest 5 titles unless the user already gave the final one. The user reviews the draft first. Deeper web verification happens only when the user asks, and only for the items they name.

## Local settings (optional)

A project can keep its own settings in one file, so the shared skill stays free of personal content. The project's instructions (for example `AGENTS.md`) name that file. If none is named, use the defaults below. The file may set:

- **Video folder:** where each video's folder goes (default `video/` in the project).
- **Default voice:** a voice profile to use when neither the user nor the format names one.
- **Research tools:** a different order or extra tools for step 3. Without it, `references/research-tools.md` applies as written.
- **Extra formats:** a table of formats that are not packs (key, aliases, script template, voice, samples, extra rules). They behave like a pack's `format.md`, with paths from the project root.

Nothing in this folder depends on the file existing.

## Checks before finishing

1. The hook and the structure follow the script template, and the script template's own checklist is satisfied.
2. The voice matches the format's voice profile, and the rules in `references/writing-rules.md` hold: formatting, how sources are named in the spoken text, the AI-sounding checks for the script's language, the 60-second read-aloud test and the output mode.
3. Every name, number, date and quote traces to a dossier entry. Own-knowledge items follow `references/research.md` section 9.
4. The length matches the target for the language (`references/writing-rules.md`, Length). If `Personal: yes`, the placeholders follow its Personalization section.

## Never do

- Invent facts, quotes, numbers, dates or dialogue (fiction mode is the only exception, see `references/writing-rules.md`).
- Write "first", "only" or "never" without checking it.
