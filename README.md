# Frothed Tonkotsu, Torched Chashu

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/MiftzAff/perfect-ramen-1a64c636/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/MiftzAff/perfect-ramen-1a64c636/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

> Simmer 1kg pork bones+ginger 8h; whisk 30ml shoyu tare+1tsp black garlic oil into 350ml tonkotsu broth, add 120g straight noodles boiled 60s, top torched chashu, ajitama, scallion; trick: froth 10s.

**198 / 200 characters, one line.**

## Why it's cookable

Every clause is an instruction with a number attached, in the order you'd
actually cook it. The broth is built, not assumed: 1kg pork bones and ginger
simmered 8 hours, 350ml per bowl. Seasoning is measured — 30ml shoyu tare plus
1tsp black garlic oil whisked into the broth, so the bowl is salted by the tare,
not by guesswork. The noodles are specified by type, weight, and time: 120g
straight Hakata-style noodles boiled exactly 60s, firm enough to stand up to a
rich tonkotsu. Toppings compose the bowl rather than listing it: torched chashu
for char, ajitama for richness, scallion for freshness. Nothing in the line is
a slogan; a cook could shop from it and serve from it.

## The trick

Froth the broth for 10 seconds before it meets the noodles. Tonkotsu is heavy;
a short blitz with an immersion blender aerates it into a cappuccino-like foam
that carries the black garlic aroma, lightens each mouthful, and coats the
straight noodles instead of pooling under them. It's one memorable, repeatable
move — and the torched chashu echoes it with a second hit of char.

## Run

```bash
python3 main.py
# writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
MAKEFUN_OUTPUT_DIR=/tmp/ramen-out python3 main.py && cat /tmp/ramen-out/entry.txt
```

`main.py` validates the line before writing: non-empty, single line, ≤200
chars, and containing every required beat (broth build, noodle timing,
seasoning amounts, toppings, and the trick). Standard library only.
