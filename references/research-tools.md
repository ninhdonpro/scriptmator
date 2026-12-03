# Research tools

Which tool to use for each research job, in what order, and what to do when it fails. The process and the evidence rules are in `research.md`. This file only says how to get the material.

Use the tools the session actually has. Each job below lists a first choice and then backups. If a tool is not connected, skip it and take the next one. The local settings file may reorder the list or add tools, and what it says wins.

## Tool names

| Short name | What it is | How to recognise it |
|---|---|---|
| TubeMator | YouTube research and scraping tools (web search, site crawl, transcripts, comments, social search) | Tools named `research_*_start`, polled with `research_job_status` |
| VidIQ | YouTube search, transcripts and comments | Tools named `vidiq_*` |
| Apify | Marketplace of scraper actors (YouTube, Reddit, TikTok, websites) | Tools such as `call-actor`, `search-actors` |
| Supadata | Page scraping and transcripts | Tools named `supadata_*` |
| Built-in | WebSearch, WebFetch, `curl`, the Wikipedia API | Always available |

## 1. Web search and reading pages

1. WebSearch to find pages, WebFetch to read them.
2. WebFetch returns a summary, not the page. For every page whose facts go into the script, save the full text as the raw page (`curl`, the Wikipedia API or the blocked-page route below) so the check in step 6 has something real to compare against.

## 2. Pages that will not open

Applies to a 403 or 404, an empty page, a page that returns only a summary or a search snippet, and Wikipedia when `curl` is blocked.

1. TubeMator: `research_website_crawl_start` for a URL, `research_web_search_start` for a search, then `research_job_status` until it finishes.
2. Another scraper the session has: Supadata `supadata_scrape`, or an Apify website crawler actor (run a small batch and report the cost).
3. Only after every route has failed, mark the fact `[unopened]` in the dossier. Never mark a page unopened before the routes above have been tried.

## 3. Video transcripts

Try in this order. Move to the next tool when one fails (a queue error after one retry, or an empty or truncated result).

1. TubeMator: `research_youtube_transcript_start`.
2. VidIQ: `vidiq_video_transcript`.
3. Apify: a YouTube transcript scraper actor, run in a small batch with the cost reported.
4. Supadata: `supadata_transcript`.

Say which tool each transcript came from. If all fail, say so and do not invent the transcript. Save every transcript under `<video folder>/<slug>/research/transcripts/`.

## 4. Social and video search (section 8 of `research.md`)

1. TubeMator: the `research_*_start` search and comment tools for YouTube, TikTok, Reddit and Facebook (for example `research_youtube_search_start`, `research_tiktok_search_start`, `research_reddit_search_start`, `research_facebook_search_start`, `research_youtube_comments_start`). X, Quora, Threads and Instagram only when the user names them.
2. VidIQ: `vidiq_youtube_search` and `vidiq_video_comments` for YouTube.
3. Apify: a Reddit, YouTube or TikTok scraper actor, run in a small batch with the cost reported.

## 5. Credits and failures

- **Credits.** Before a batch on a paid tool, check the balance if the tool has a free check (TubeMator: `get_credit_balance`).
- **Queue errors.** Wait a few minutes and retry once, then move to the next tool and report the failure.
- **Never invent** what a failed tool would have returned.
- **Agent briefs.** A research agent does not know these rules, so every brief repeats the routes it needs (sections 2 to 4) and the time cap.

## 6. When no research tool is connected

Use only the built-in tools. Say so in the brief. Pages that will not open stay `[unopened]`, and videos without a transcript are not used as a source.

## 7. Other TubeMator uses (optional)

- **Channel voice.** When the user names a YouTube channel and the format has no voice of its own, read the channel's voice profile with `list_channels`, `get_channel` and `get_voice_profile`.
- **Script templates and saving ideas.** Use TubeMator script templates, or write video ideas into TubeMator, only when the user asks.
