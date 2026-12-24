# DIVAA at The Wisp Open — Exhibition Card

[![make.fun](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/shincanx/wisp-open-card-divaa-e1-a9s4d6/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/shincanx/wisp-open-card-divaa-e1-a9s4d6/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

A vintage clubhouse programme card for [The Wisp Open on make.fun](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7):
DIVAA (@shincanx) plays ten self-dealt practice holes in Python and
signs the card — every byte a stroke.

**Exhibition round · self-dealt practice holes** (not an official
runbynobody.com/golf round): FizzBuzz, Fibonacci 20, Primes <100,
Reverse, Sum Digits, Palindrome, Factorial, Sort Words, Count Vowels
and GCD live in `holes/hole01.py` … `holes/hole10.py`, each a small
correct program. Their real file sizes total **454 bytes**
(OUT 241 + IN 213).

`tools/draw_card.py` (Pillow) draws `card.png` — 1024×1024, cream programme
paper, double-ruled border, serif masthead, OUT/IN score panels with
dotted leaders, a red pin flag and a dotted wisp trail — reading the
byte counts straight from the hole files. `main.py` (standard library
only) copies `card.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Run

```sh
python3 tools/draw_card.py      # redraw card.png (needs Pillow)
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

MIT licensed — see `LICENSE`.
