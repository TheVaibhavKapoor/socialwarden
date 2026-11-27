<div align="center">

![socialwarden](assets/banner.svg)

[![CI](https://github.com/TheVaibhavKapoor/socialwarden/actions/workflows/ci.yml/badge.svg)](https://github.com/TheVaibhavKapoor/socialwarden/actions/workflows/ci.yml)
[![Playground](https://img.shields.io/badge/playground-try_it_free-brightgreen)](https://thevaibhavkapoor.github.io/socialwarden/)
![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)

### [**Try it in your browser, free, no sign-up →**](https://thevaibhavkapoor.github.io/socialwarden/)

</div>

**Turns your post statistics into a short list of where to publish, what dropped and what to try.** Built for creators, marketers and anyone building in public.

![Dashboard from the sample data](assets/dashboard.png)

## Why use it

- **Free and private.** No account, no API key, no dependencies. The command line makes no network calls, and the playground processes your data in your browser tab.
- **Answers, not charts only.** A prioritised list of what to do next, each with the reason.
- **Your files.** Plain CSV in, Markdown, JSON or an HTML dashboard out.
- **Works with AI assistants.** An [MCP server](docs/mcp.md), a [skill](skills/socialwarden/SKILL.md) and a [Claude Code agent](.claude/agents/socialwarden.md) are included.

The checks are fixed rules, not an AI model, so the same data gives the same answer.

## Three ways to use it

| Way | How |
|---|---|
| Browser | [Open the playground](https://thevaibhavkapoor.github.io/socialwarden/) |
| Command line | Install below |
| AI assistant | [Connect the MCP server](docs/mcp.md) |

## Install

```bash
git clone https://github.com/TheVaibhavKapoor/socialwarden.git
cd socialwarden
pip install .
socialwarden demo
```

## Everyday commands

```bash
socialwarden init                          # empty files in ./data
socialwarden import export.csv            # bring in a CSV export
socialwarden add date=2026-01-14 platform=linkedin title="New post" format=text impressions=800 likes=30
socialwarden update --where title="New post" likes=45
socialwarden run                           # today's brief
socialwarden run --format html --out brief.html
socialwarden watch                         # keep brief.md current
socialwarden snooze ID --days 7
socialwarden check                         # find mistakes in your data
```

`add`, `update` and `import` validate the whole file before saving and keep a `.bak` copy of the previous version.

## Sample output

All sample data is fictional. This is the real output for 15 January 2026:

```markdown
# socialwarden brief for 2026-01-15

- linkedin: 2 post(s) in 14 days, engagement 2.2%
- youtube: 1 post(s) in 14 days, engagement 7.8%

## Do next

1. **Review the drop on linkedin** `1140de2f` (high)
   Engagement fell from 6.6% to 2.2% between the last two 14-day periods.
2. **Publish on youtube** `51204404` (medium)
   Last post was 8 days ago.
3. **Try more carousel posts on linkedin** `f5d40916` (low)
   6.6% engagement over 2 posts, against 2.2% for text over 2 (last 90 days; a small sample is only a hint).
```

## Your data

- `posts.csv`: `date`, `platform`, `title`, `format`, `impressions`, `likes`, `comments`, `shares`

See [data format](docs/data-format.md), including recognised column names.

## How it decides

- A platform is quiet after more than 3 days without a post.
- A drop of more than 20% in engagement between two 14-day periods is flagged (2 posts in each).
- Engagement is (likes + comments + shares) / impressions. Format advice uses the last 90 days.

Change the numbers in [configuration](docs/configuration.md).

## Documentation

[Getting started](docs/getting-started.md) · [Data format](docs/data-format.md) · [Configuration](docs/configuration.md) · [Daily automation](docs/automation.md) · [AI assistants](docs/mcp.md) · [Privacy](docs/privacy.md)

## Limitations

You supply the numbers: no platform API, no auto-posting, no scraping. Small samples are hints, not proof. This is an early release (0.2.0) without real-world usage reports yet: [tell us what breaks](https://github.com/TheVaibhavKapoor/socialwarden/issues).

## Contributing

Ideas and fixes are welcome. Read [CONTRIBUTING](CONTRIBUTING.md). If this helps you, a star helps others find it.

## The Warden family

| Agent | What it does | Try |
|---|---|---|
| [dealwarden](https://github.com/TheVaibhavKapoor/dealwarden) | Turns a CRM export into a short list of deals to follow up, fix or close. | [Playground](https://thevaibhavkapoor.github.io/dealwarden/) |
| [vitalwarden](https://github.com/TheVaibhavKapoor/vitalwarden) | Compares your last week with your own earlier baseline in sleep, steps, resting heart rate, water and mood. | [Playground](https://thevaibhavkapoor.github.io/vitalwarden/) |
| [lifewarden](https://github.com/TheVaibhavKapoor/lifewarden) | Turns your tasks and habit log into what is overdue, what is neglected and which streak is at risk. | [Playground](https://thevaibhavkapoor.github.io/lifewarden/) |

## License

MIT © 2026 Vaibhav Kapoor
