# Agent reach research

## Route by platform

Use the route for each platform the user names. If a route fails, report the gap.

| Platform | Find | Read | Watch out for |
|---|---|---|---|
| Web | `browser.search` | `browser.open` | Snippets are not sources |
| Reddit | `browser.search` for `site:reddit.com <words>` | `browser.open` on the thread, or `browser.browse` if blocked | Check post date and top replies |
| X | `browser.search` for `site:x.com <words>`, plus `social.search` if it returns X posts | `browser.browse` on the post | Often needs sign-in and search coverage is partial |
| YouTube | `browser.search` for `site:youtube.com <words>` | `browser.browse` for date, description and transcript | Without a transcript, do not claim what the video says |
| GitHub | `browser.open` on a search URL below | `browser.open` on the repo, issue or release | Unauthenticated search allows about 10 requests a minute |
| RSS and Atom | Look for the feed link on the site | `browser.open` on the feed URL | Feeds hold recent items only |
| Instagram, Facebook, Threads | `social.search` | Platform connectors where available | Private content stays private |

GitHub search URLs, with `is:pull-request` in place of `is:issue` for pull requests:

```text
https://api.github.com/search/repositories?q=<words>&sort=stars
https://api.github.com/search/issues?q=<words>+is:issue+created:>YYYY-MM-DD
```

If a YouTube page shows no transcript and `yt-dlp` is installed, fetch the captions with `muse.exec`. Ask before installing it.

```bash
yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs "en.*" -o "%(id)s" "<video URL>"
```

## Read the primary source

- Open the original post, video page, repo or feed rather than trusting snippets.

- Capture author, date and link for every claim you will rely on.

- Say which platforms could not be read and why instead of filling gaps.

## Synthesise with receipts

- Group findings by theme and separate firsthand reports from commentary.

- Cite sources inline so the user can check each claim.

- Flag disagreement between sources instead of averaging it away.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Watch a topic with a scheduled check when the user wants new posts surfaced over time.
