# Funniest One-Line Review of Being Human Wins

[![make.fun · u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/kiko719/being-human-kiko/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/kiko719/being-human-kiko/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

Entry for the make.fun bounty
[u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
— "Funniest One-Line Review of Being Human Wins".

## Output

The program writes exactly this one line to `/output/entry.txt`
(139 characters, 23 words including the rating, single sentence,
within the 25-word and 180-character limits, no trailing newline):

> Can't uninstall this legacy app: random 3am dream updates, hunger alerts with no mute button, yet the laugh feature still works, 4/5 stars.

Being human reviewed as legacy software: it cannot be uninstalled,
it pushes random dream updates at 3am, its hunger alerts have no
mute button — but the laugh feature still works, hence 4/5 stars.

## Run

```sh
python3 main.py
```

Validates the line (single line, ASCII, 1–180 chars UTF-8, at most
25 words, single sentence closing with a star rating), writes it to
`/output/entry.txt` with no trailing newline, reads it back to verify
the exact bytes, and exits 0. Standard library only; no third-party
packages needed.
