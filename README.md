# Scriptmator

**A skill for AI coding agents that writes long-form video scripts: researched, reviewed and sourced.**

Scriptmator turns a topic or a working title into a spoken script anywhere from a few minutes to a few hours long. Every script goes through the same seven-step process, so quality does not depend on how well you prompted that day. Formats are plug-in packs: drop a folder into `formats/` and the next run picks it up.

It works with [Claude Code](https://claude.com/claude-code) and other agents that load `SKILL.md` skills.

## Why Scriptmator

- **Research first.** Facts are collected into dossiers with a source on every line, and the raw pages are saved so the draft can be checked against something real.
- **Outline before prose.** You approve the outline before a single line of the script is written.
- **A mandatory independent review.** After every draft, a fresh reviewer agent checks the format, depth, repetition against your earlier scripts, voice, and how the script sounds when read aloud. Every failed check is fixed in one round.
- **Honest about what is unverified.** Each script ships with a `sources.md` that lists the links used and flags every claim that rests on one source, is disputed, or could not be opened.
- **Any language.** The script is written in the language of the title.
- **Modular formats.** The shared process lives once in the core. A format adds only its own template, voice and rules.

## How it works

| Step | What happens |
|---|---|
| 1. Brief | Confirms the format, language, length, voice, research limit and output mode |
| 2. Resolve the format | Scans `formats/*/format.md`, matches the format by key or alias, loads its template and rules |
| 3. Research | Gathers sources into dossiers, saves raw pages, records data gaps and content gaps |
| 4. Outline | Fills the format's template with real material and waits for your approval |
| 5. Draft | Writes the script in passes, following the format's voice and the shared writing rules |
| 6. Check and review | An independent reviewer agent grades the draft; every failure is fixed |
| 7. Save and report | Writes `script.md`, `sources.md` and `notes.md`, then reports what was left out and what is unverified |

Each video gets its own folder:

```
video/<slug>/
  script.md      the spoken script
  outline.md     the approved outline
  sources.md     links used, plus a list of unverified claims
  notes.md       content gaps and ideas for related videos
  research/      dossiers and raw pages
```

## Formats

The core ships with one format, `default`: a general-purpose structure (hook, body sections with open loops, closing) that works for any topic and doubles as the model for your own packs. Every other format is a separate pack that you add to `formats/`, so you install only the ones you need. Call a format by key or alias, for example "format: edutainment". With no format named, `default` is used.

Optional packs, distributed separately:

| Key | What it is |
|---|---|
| `edutainment` | A host teaches real facts in a funny voice: a chain of items, fact first, joke second |
| `storytelling` | A long narrated rise-and-fall story with a curiosity hook, chapters and cliffhangers |

## Install

Clone the repository into your project's skills folder:

```bash
git clone https://github.com/ninhdonpro/scriptmator.git .claude/skills/scriptmator
```

Then ask your agent:

```
Write a script. Title: How Compound Interest Really Works

With no format named, Scriptmator uses `default`. To use another format, say so: `Format: edutainment`.
```

Scriptmator asks only for what it cannot guess (the topic and the format), then runs the seven steps.

## Add a format

A format is a self-contained folder in `formats/`:

```
formats/<key>/
  format.md            the card: key, aliases, mode, and paths to the files below
  script-template.md   the structure of the script and its checklist
  guide.md             the format's own rules
  references/          optional: voice profile and other references
  examples/            optional: sample scripts
```

To install a format, unzip its folder into `formats/`. To remove it, delete the folder. There is no registry to edit. To check every pack:

```bash
python3 scripts/validate-formats.py
```

The full pack layout and the `format.md` fields are documented in [`formats/README.md`](formats/README.md).

## Local settings

Personal settings never belong in the shared skill. Keep them in a file inside your own project and point your agent to it:

- where video folders go
- a default voice profile
- research tools and rate limits
- extra formats that are not packs yet

[`local.example.md`](local.example.md) is a template.

## Repository layout

```
SKILL.md              the shared seven-step process
references/           research, research tools, retention, writing rules, review
formats/default/      the built-in general-purpose format
formats/<key>/        one folder per extra format pack you add
scripts/              validate-formats.py
local.example.md      template for your own settings
```

## About

Scriptmator is built by **Ninh Đôn**, founder and CEO of ND Group, who helps individuals and businesses build businesses with AI.

Website: [ninhdon.com](https://ninhdon.com/)
