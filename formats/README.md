# Format packs

Each folder here is one format. To add a format, unzip its pack into this folder. The next run of `scriptmator` finds it by scanning `formats/*/format.md`. No registry to edit. To remove a format, delete its folder.

To check every pack (optional), run from the skill folder:

```bash
python3 scripts/validate-formats.py
```

## Pack layout

```
formats/<key>/
  format.md            required: the card (fields below)
  script-template.md   required: the structure of the script and its checklist
  guide.md             required: the format's own rules (steps that differ, never-do list)
  references/          optional: voice profile and other references
  examples/            optional: sample scripts
```

All paths in a pack are relative to the pack's own folder, so a pack works wherever the skill is installed. A pack never links to files outside itself, except that it relies on the core `scriptmator` steps (research, retention, writing rules, review).

## `format.md` fields

Put them in a YAML block at the top of the file. Text after the block is free (a short description for people).

| Field | Required | Meaning |
|---|---|---|
| `key` | yes | Short name, lowercase, hyphens. Must match the folder name. |
| `aliases` | no | Other names the user can say, as a list: `[story, kể chuyện]`. |
| `name` | no | Display name. |
| `mode` | no | `B` locks clean narration (no editor notes or markers). Leave out to let the user choose. |
| `template` | yes | The script template file, relative to the pack. |
| `guide` | yes | The format's rules file, relative to the pack. |
| `voice` | no | The voice profile file, relative to the pack. Leave out to use the default voice rule. |
| `samples` | no | A sample file or folder, relative to the pack. |
| `core` | no | The core version the pack was made for, for example `">=1"`. |

## Making a pack

Copy `formats/default` (the shortest pack), rename the folder, then change `format.md`, the template, the guide, the voice profile and the samples. Run the validator.
