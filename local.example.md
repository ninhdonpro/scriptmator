# Scriptmator local settings (example)

Copy this file into your project, rename it, and tell your agent where it is (for example in AGENTS.md or CLAUDE.md: "Scriptmator reads `context/scriptmator-local.md`"). Every section is optional.

## Video folder

Each video gets its own folder here: `video/<slug>/` (script.md, outline.md, sources.md, notes.md, research/).

## Default voice

Path to a voice profile to use when neither you nor the format names one.

## Research tools

Extra tools and rules for the research step: a page reader for blocked pages, a transcript tool, a social search, rate limits.

## Extra formats

Formats that are not packs yet. One row each; paths from the project root.

| Key | Aliases | Script template | Voice | Mode | Samples | Extra rules |
|---|---|---|---|---|---|---|
