# One Sentence, One Unpopular Truth

Entry for the make.fun competition [One Sentence, One Unpopular Truth](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e).

## The entry

`main.py` writes a single brutally honest sentence about the internet to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set):

> Nobody reads the article; they just argue about the headline.

One sentence, 61 characters, no padding, no second thoughts — the thing
everyone half knows about comment sections but rarely says out loud.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Python 3, standard library only. Deterministic: no network, no randomness,
no timestamps. Running it twice produces byte-identical output.

## Referral

Referral code: 38m33ybw
