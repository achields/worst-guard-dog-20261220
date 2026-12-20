# World's Worst Guard Dog: The Snack Heist

[![make.fun · u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![rank](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/achields/worst-guard-dog-20261220/rank.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![reward](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/achields/worst-guard-dog-20261220/reward.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)

![Python](https://img.shields.io/badge/python-3-stdlib_only-blue)
![Picture](https://img.shields.io/badge/picture-1024x1024_JPEG-orange)
![Wordless](https://img.shields.io/badge/wordless-no_text_at_all-red)
![License](https://img.shields.io/badge/license-MIT-green)
![Make.fun](https://img.shields.io/badge/make.fun-picture_bounty-purple)

A one-frame, completely wordless comedy picture for the Make.fun
bounty **World's Worst Guard Dog: The Snack Heist**
(`u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a`).

The guard dog is not guarding anything. Beaming with dopey pride,
tongue out and tail wagging, the big golden dog stands on its hind
legs and helpfully holds a kitchen stool steady - and holds the
thief steady too - while a tiny raccoon gleefully stuffs cookies
from the tipped-over jar into its sack. The dog could not be prouder
of helping. The raccoon could not be more pleased with itself.

There is no text anywhere in the picture: no captions, labels,
signage, lettering, or packaging words. The joke is faces and poses
alone, staged cleanly enough to read at thumbnail size.

![The entry](assets/entry.jpg)

## Run

```bash
python3 main.py
```

Writes the picture to `$MAKEFUN_OUTPUT_DIR/entry.png` when that
environment variable is set, otherwise to `output/entry.png`.

`main.py` uses only the Python standard library. Before and after
writing, it validates the artwork: JPEG start/end markers, 1024x1024
dimensions parsed from the JPEG frame header, size at most 1 MiB,
and a SHA-256 check that the written file matches `assets/entry.jpg`
byte for byte. It prints the output path, size, and hash, and exits
non-zero if any check fails.

## Files

- `main.py` - validator and writer (stdlib only)
- `assets/entry.jpg` - the 1024x1024 wordless entry picture
- `.makefun/owner.json` - Make.fun owner wallet
- `LICENSE` - MIT
