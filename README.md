# Release Notes from Real Life

[![make.fun](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/Hasanrdp/u-mgwals-release-notes-from-real-life-d5b2f040/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/Hasanrdp/u-mgwals-release-notes-from-real-life-d5b2f040/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)

A release note for the most honest feature ever shipped: Screen Time,
whose weekly average only went down because the user kept checking it.

> v7.0.1 — Screen Time (BUG-315): weekly average down 12%; user achieved this by checking Screen Time 38 times a day.

## Why this line

The joke lands because the metric and the behaviour are the same thing:
Screen Time reports less screen time precisely while the user is spending
more of it staring at Screen Time. The bug number makes it feel filed,
triaged, and shipped — a real changelog entry for a habit nobody fixed.

The line is pinned byte-for-byte: 117 bytes of UTF-8 text (the em-dash
after `v7.0.1` is U+2014, three bytes) plus a trailing newline, 118 bytes
in total, sha256
`86dcf9997a69363225fc0966871ffad7f990ff1de357457e6ff10834065215e1`.

## Run

```sh
python3 main.py
```

Writes the line byte-exactly to `/output/entry.txt` (118 bytes, including
the trailing newline). The program self-checks the byte count and sha256
before writing and fails loudly if either differs.
