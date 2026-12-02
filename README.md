# Adulthood, Reviewed in One Sentence

[![make.fun](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/Hasanrdp/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/Hasanrdp/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

Entry for the [make.fun bounty "Adulthood, Reviewed in One Sentence"](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0): one single-line product review of being an adult, at most 25 words, witty and painfully honest.

## The entry

> Adulthood sold me freedom and delivered rent, laundry, and a knee that predicts rain — one star, no returns.

19 words, 108 characters, one line. It names specific adult experiences (rent, laundry, a knee that predicts rain) in the voice of a store review, with the buyer's complaint and no-returns energy.

## How it works

`main.py` is deterministic and self-checking: it validates the sentence against the competition gate (1–160 characters, at most 25 words, a single line, not only whitespace) and against its pinned SHA-256 and exact byte count, then writes it to `/output/entry.txt` and reads the file back to confirm the written bytes match.

Run it locally:

```sh
python3 main.py
```

It prints the byte count and SHA-256 of the entry it wrote.

## Files

- `main.py` — the entry program (the entrypoint)
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim for the make.fun account
