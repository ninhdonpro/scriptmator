# Writing rules (shared by every format)

## Spoken style

- Write to be heard. Read every line aloud and rewrite where you stumble.
- Use the simplest words that carry the meaning. Explain a technical term right after you use it.
- Vary sentence length. A run of three very short sentences in a row is a sign of machine writing, unless the voice profile asks for a deliberate punch.
- Never assume the viewer knows the background. Explain the era, the term and the rule as you go.
- Entertain without sensationalizing, and respect the subject.

## Formatting

- No em dash. Use a period, a comma, a hyphen "-" or a connecting word. Use colons rarely.
- No emoji in the spoken script. The only exception is whatever the voice profile explicitly allows (some voices allow a mark such as 📌 for a bonus tip).
- Capital letters for emphasis follow the voice profile (some voices allow it very rarely, storytelling none). Standard terms and abbreviations are written as the voice profile says.
- The text must read smoothly when fed straight into a voice tool. No URLs or odd symbols inside the spoken text.

## Naming sources in the script

Viewers cannot remember many source names, and a script that opens every fact with "according to X" sounds dry and can get monetization switched off for repetitive content. The full source list lives in `sources.md`, not in the spoken text.

- **Sure facts: say them straight.** No "according to A, according to B" in front of a fact that reliable sources agree on.
- **Shorten long names.** A long or complicated name (a research team, society, institute or outlet) becomes one short clause ("a research team in Sydney working with farmers in the Okavango Delta"). A short name that matters stays (the Merck manual, UNESCO).
- **Name a source only when it earns it:** the claim is still disputed, it is sensitive (who said what, and the viewer must not mistake it for fact), or it rests on one weak source such as a single video, post or article.
- **A soft hedge is fine for a weak source.** Use a short, natural phrase in the format's voice, and keep it vague on purpose ("được biết", "nghe nói", "có nguồn ghi", "theo một bài mình đọc được"; the pronoun follows the voice profile). The hedge must match what the dossier really has: a single-source or video-only fact. Never use a hedge to cover a fact with no source at all. That fact is cut.
- **No repeated frame.** Do not open every section with "theo nghiên cứu" or the same hedge. Vary it or leave it out.
- Every fact that carries a hedge is also listed in the "Chưa kiểm chứng" section of `sources.md`, with the full source name and link.

## Output modes

- **Mode A (editor), default.** Spoken text. Visual notes, timestamps and acting directions are added only when the user asks for them: `[VISUAL:]`, `[B-ROLL:]`, `[CLIP:]`, `[TEXT ON SCREEN:]`, `[SPLIT SCREEN:]`. Pace the visuals to the story: cut faster at tension, slower when the viewer needs to feel or process, hold a shot that must play out. A format whose `format.md` sets `mode: B` overrides this.
- **Mode B (voice).** Spoken text only, for a TTS or automated pipeline. No brackets, no timestamps, no acting directions, no speaker labels. Concrete wording (people, places, objects, times) is fine because it is ordinary good writing. Do not write a sentence whose only job is to describe a picture.
- **Switching.** A to B: delete the notes, timestamps and directions. B to A: add notes that fit each section. For TTS: also strip speaker labels and URLs.
- If the mode is unclear and cannot be guessed, ask one short question.

## AI-sounding writing

Check the draft against the list for the script's language, then read it aloud as if telling a friend over coffee. If it sounds stiff, rewrite it.

**General (any language)**

| Mistake | Fix |
|---|---|
| A string of choppy fragments ("No fluff. No filler.") | Join them with connecting words |
| A setup phrase before a colon ("The problem is:", "In short:") | Delete the setup phrase |
| Opening with "Most people...", "Most founders..." | Use a specific point of view |
| "It's not X, it's Y" over and over | At most once per script |
| Suspicious statistics (47%, 73%, 37 days) | Use real numbers from a dossier, or cut |
| Empty buzzwords (powerful, groundbreaking, game-changing) | Use a concrete result |
| "AI guru" voice ("the thing no one tells you") | Use a real person's voice |
| Reciting numbers like a machine | Tell them the way you would say them to a friend |

**Vietnamese (a starting list, grow it from the user's feedback)**

| Mistake | Fix |
|---|---|
| Heavy or administrative words ("tiến hành", "nhằm mục đích", "đáng chú ý là", "thông qua việc") | "làm", "để", plain connectors |
| Openers like "Trong thế giới ngày nay", "Hãy cùng khám phá", "Bạn có biết rằng...?" | Start with the point |
| "Không chỉ... mà còn..." in every paragraph | Use it rarely |
| Closers like "Tóm lại," or "Nhìn chung," after every section | Cut, or end on the next hook |
| Stacked abstract words ("tối ưu hóa", "đột phá", "mang lại giá trị") | Name the concrete result |
| A chain of 3 or more very short sentences about the same idea | Merge them with connecting words |

## Length

- Estimate with 180 spoken words per minute in English. For Vietnamese, use 1.4 times the English count (words split by spaces).
- Count only spoken words. For the hook, follow the script template's word count.

| Video length | English words | Vietnamese words |
|---|---|---|
| 10 min | about 1,800 | about 2,500 |
| 20 min | about 3,600 | about 5,000 |
| 30 min | about 5,400 | about 7,600 |
| 45 min | about 8,100 | about 11,300 |
| 60 min | about 10,800 | about 15,100 |

## Long scripts (over about 3,000 words)

Write in passes of at most 3,000 words. Longer than that, the tone drifts, facts get shaky and the pacing breaks.

1. Outline the whole video first (step 4), with a rough time and the dominant emotion for each section.
2. Write the hook and the first section. Keep the last 2-3 sentences as the tone anchor.
3. Write each remaining section. Work from the full outline, a short rolling summary of what is written, the tone anchor and the voice profile loaded in step 5, not the whole text. End each section on a line that pulls the viewer into the next.
4. When all sections are done, review the tone across the whole script: energy, rhythm, voice.

Avoid writing sections out of order, forgetting the outline, and letting one section pass 3,000 words.

## Personalization (only when `Personal: yes`)

Insert `<!-- PERSONALIZE: suggestion -->` where only a human can add something real: a personal experience, a personal opinion, a reaction to a point, local or cultural context, or a direct question to the viewer. The writer's own analysis stays in the body text, and the placeholders stay empty for the human. Strip them in Mode B. A format whose registry row locks Mode B does not use them: ignore `Personal: yes` for it and say so in the report.

## Fiction mode

Only when the user says so explicitly. Then the plot, characters and scenes may be invented, and fact-checking is off. Every other rule still applies. The report says it is not a true story.
