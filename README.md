![socialwarden](assets/banner.svg)

[![CI](https://github.com/TheVaibhavKapoor/socialwarden/actions/workflows/ci.yml/badge.svg)](https://github.com/TheVaibhavKapoor/socialwarden/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)

**Reads your post statistics and tells you which platform has gone quiet, where engagement fell and which format to try.**

It is a small rule-based agent: leave it running and it rewrites your brief whenever your data or the date changes. No AI model, no account, no network calls. Your data stays on your computer.

> Version 0.1: an early, deliberately simple release.

## Quickstart

```bash
git clone https://github.com/TheVaibhavKapoor/socialwarden.git
cd socialwarden
pip install .
socialwarden demo
```

## Real output from the demo

Produced by `socialwarden demo --today 2026-01-15` (all data is fictional):

```markdown
# socialwarden brief for 2026-01-15

- linkedin: posts in 14 days: 2, engagement 2.2%
- youtube: posts in 14 days: 1, engagement 7.8%

## Do next

1. **Review the drop on linkedin** `1140de2f`
   Engagement fell from 6.6% to 2.2% between the last two 14-day periods.
2. **Publish on youtube** `51204404`
   Last post was 8 days ago.
3. **Try more carousel posts on linkedin** `f5d40916`
   6.6% engagement over 2 posts, against 2.2% for text over 2 (last 90 days; a small sample is only a hint).
```

## Use your own data

Put your files in a folder called `data`, then:

```bash
socialwarden run                      # print today's brief
socialwarden watch --out brief.md     # keep running and keep brief.md current
socialwarden snooze ID --days 7       # hide an action for a while
```

`posts.csv`: `date, platform, title, format, impressions, likes, comments, shares`.

`demo` writes sample files you can copy; it never overwrites existing ones. The `data` folder is in `.gitignore`. Do not commit personal data.

## How it decides

Engagement is (likes + comments + shares) / impressions. It flags more than 3 days without a post, and a drop of over 20% between two 14-day periods.

## Limitations

You supply the numbers. No platform API, no auto-posting, no scraping. Small samples are hints, not proof. `watch` runs only while the process is running.

## Roadmap

Importers for platform export files, posting-time analysis.

## The Warden family

[dealwarden](https://github.com/TheVaibhavKapoor/dealwarden) · [vitalwarden](https://github.com/TheVaibhavKapoor/vitalwarden) · [lifewarden](https://github.com/TheVaibhavKapoor/lifewarden)

## License

MIT © 2026 Vaibhav Kapoor
