# Getting started

You need Python 3.10 or newer and git.

```bash
git clone https://github.com/TheVaibhavKapoor/socialwarden.git
cd socialwarden
pip install .
socialwarden demo
```

Then use your own data:

```bash
socialwarden init
socialwarden add date=2026-01-14 platform=linkedin title="New post" format=text impressions=800 likes=30
socialwarden run
```

If the `socialwarden` command is not found, use `python -m socialwarden` instead.

No install? [Use the playground](https://thevaibhavkapoor.github.io/socialwarden/).
