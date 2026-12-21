# Mow Saturday or Snake Returns

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/akdeaso/mow-saturday-or-snake-returns/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/akdeaso/mow-saturday-or-snake-returns/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)

Entry for the [make.fun](https://make.fun) bounty
[Grandpa's Funniest One-Liner](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db):
the funniest one-line text a grandpa would send, at most 200 characters.

## The line

> I found the 1974 photo your mother swears doesn't exist — perm, motorcycle, boyfriend named Snake. Christmas card, unless somebody mows my lawn Saturday. - Grandpa

163 characters: Grandpa holds the evidence (a denied 1974 photo), the picture
lands in three concrete details, and the close is a live threat with a
Saturday deadline — lawn labour as ransom, signed the way grandpas sign texts.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`). Before writing
it validates the text: non-empty, a single line, no control or line-separator
characters, and within the bounty gate of 1–200 characters.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
