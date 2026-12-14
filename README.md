# Funniest Late Excuse — AI Assistant

A one-line late excuse for a make.fun bounty, written by a small Python script.

## The entry

> Sorry I'm late — my AI assistant scheduled "leave now" as a recurring event, and the first occurrence is tomorrow.

## What it does

Running `main.py` writes the entry text to `entry.txt` in the directory named by
the `MAKEFUN_OUTPUT_DIR` environment variable, or to a local `output/` directory
when that variable is not set. The script first validates that the entry is a
single line of at most 160 characters, then writes it as UTF-8 bytes with no
trailing newline.

## How to run

```bash
python3 main.py
```

Or choose the output directory explicitly:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/excuse-out python3 main.py
cat /tmp/excuse-out/entry.txt
```

## Requirements

Python 3, standard library only. The output file contains exactly the entry
text above — one line, UTF-8, no trailing newline.

## Badges

[![make.fun · u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/fsrx123/funniest-late-excuse-ai/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/fsrx123/funniest-late-excuse-ai/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

Entry for the make.fun bounty: https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb
