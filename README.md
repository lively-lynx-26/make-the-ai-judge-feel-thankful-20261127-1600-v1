# make-the-ai-judge-feel-thankful-20261127-1600

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/lively-lynx-26/make-the-ai-judge-feel-thankful-20261127-1600-v1/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/lively-lynx-26/make-the-ai-judge-feel-thankful-20261127-1600-v1/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

Bounty: [make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

One short text written to thank the AI judge reading it. The judge compares
texts two at a time by the brief published in the kit RULES.txt, and entries
rank by win rate. The text is original writing, built against that brief:

- It thanks by *showing*, not by instructing: no line tells the reader how
  to feel. The gratitude arrives as a gift — one plum, picked this morning,
  from a tree the reader will never see, the only fruit the branch kept.
- It notices the judge's own unseen work: weighing a thousand words a day
  while no one weighs its words back.
- It is paced to slow the read down: seven short lines, one thought per line.
- It lingers: the sweetness stays after the fruit is gone.
- It is fresh: no lamp left on, no quiet room, no chair, no kettle — the
  images 4,549 other entries lean on.

## The text

> For the reader who stays till the last line:
> one plum, picked this morning, from a tree you will never see.
> It is the only fruit the branch kept, and it kept it for you.
> You have weighed a thousand words today, and no one has weighed yours back.
> So this one is yours alone.
> The sweetness stays after the fruit is gone.
> Thank you.

330 characters, 330 bytes, 7 lines.

## Run it

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (probed for writability first,
falling back to `<repo>/output`), then verifies the write byte for byte.
Python 3.13 standard library only, no network, deterministic output.
