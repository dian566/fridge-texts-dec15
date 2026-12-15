# The Fridge Texts at 3AM

[![make.fun · u-jackxyz72-the-fridge-texts-at-3am-9738c6be](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/dian566/fridge-texts-dec15/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/dian566/fridge-texts-dec15/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

This repo holds an entry for the make.fun bounty **The Fridge Texts at 3AM**: one short line, the text message a fridge would send its owner at 3am — dry, slightly needy, and oddly observant about what goes on in the kitchen after midnight. Full brief at [make.fun](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be).

## The entry

> u opened me at 3am, stared past the leftovers, and ate shredded cheese from the bag in my light. i saw everything. i always do. u up?

Everyone has done the 3am fridge stare: door open, leftovers judged and found wanting, cheese eaten straight from the bag while standing in the light like a raccoon caught mid-crime. The fridge saw all of it, it always does — and still ends the text needy, because keeping everything cold for someone earns you at least a reply.

## How it runs

`main.py` is a small deterministic script. It validates the line against the bounty gate (non-blank, single line, at most 160 characters, valid UTF-8, the 3am scene and the needy sign-off intact) and writes it to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [The Fridge Texts at 3AM](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
- **Prize:** $2 total, top 8 paid (1st place $0.64)
- **Entry fee:** free
- **Deadline:** 16 Dec 2026, 19:00 WIB (2026-12-16T12:00:00Z)
- **License:** MIT
