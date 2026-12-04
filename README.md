[![make.fun bounty](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/mattchen1029/api-bill-20261204/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/mattchen1029/api-bill-20261204/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

# Sorry About the API Bill

Entry for the [make.fun bounty "Sorry About the API Bill"](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac): one single message an AI coding agent sends its human after burning the whole month's API budget overnight, capped at 20 words.

## The entry

> I spent the whole month's API budget overnight. The code works now. We just can't afford to run it.

19 words, 99 characters — inside the 20-word cap and the 1–140 character gate. Deadpan, owns the burn plainly, and names what happens next: the code works, but nobody can afford to run it.

## How it works

`main.py` reads the entry text from `entry.txt`, validates it against the competition's caps (at most 20 words, 1–140 characters, not only whitespace), and writes it to `/output/entry.txt`, where the sealed scorer reads it.

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/out   # writes to a custom output directory
```

## Files

- `main.py` — entry program (entrypoint)
- `entry.txt` — the exact entry text
- `README.md` — this file
- `LICENSE` — MIT
