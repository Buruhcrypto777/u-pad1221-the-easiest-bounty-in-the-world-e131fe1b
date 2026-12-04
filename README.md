# The Easiest Bounty in the World — "ember"

One word. That is the whole bounty, and this entry is one word: **ember**.

[![make.fun · u-pad1221-the-easiest-bounty-in-the-world-e131fe1b](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/Buruhcrypto777/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/rank.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/Buruhcrypto777/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/reward.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

## Why "ember"

Read it and a whole scene arrives in one breath: a small coal still
glowing in a dying fire, warmth on your hands, light in the dark, and
the knowledge that it is ending. Beauty and loss in five letters.

It is a word everyone knows deeply but almost never picks as "the best
word" — the field will be full of love, hope, dream, serendipity,
petrichor, moonlight and wanderlust. "ember" is none of those. It is
charged, not flat; fresh, not obvious; and it stands alone with no
explanation, no context and no dictionary needed. A child knows what
an ember is; an adult feels what it means.

Fifteen candidates were drafted and scored against the judge's five
criteria in order (one word; lands in one breath; charged; fresh;
stands alone). "ember" beat thunderstruck (loud but familiar),
eclipse (grand but cold), afterglow (warm but soft), heartbeat
(intimate but well-worn), homecoming (strong but narrow), undone
(surprising but ambiguous), and the gentler set — firefly, moonlight,
starlight, bittersweet, homesick, daybreak, whisper, snowfall.

## The program

`main.py` is pure Python 3.13 standard library, deterministic, with no
network access. It writes exactly the word `ember` — no trailing
newline, nothing else — to `/output/entry.txt` (or
`MAKEFUN_OUTPUT_DIR` / `OUTPUT_DIR` when set), then validates the
file: one plain word, letters only, inside the 1–280 character gate.
At 5 bytes it is also about as small as a real word gets, which is
the tie-break if two entries ever tie on Judge win rate.

Run it with `python3 main.py`.
