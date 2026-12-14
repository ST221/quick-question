# Quick Question

[![make.fun · u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/ST221/quick-question/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/ST221/quick-question/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

An entry for the make.fun one-line contest "One Line, Real Laughs: Life With AI Assistants".

## Run

```
MAKEFUN_OUTPUT_DIR=out python3.13 -P -s main.py
cat out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR` it writes `/output/entry.txt`, as the grader expects.

## What it does

- Writes exactly one line, the same every run.
- Checks the line before writing it: not empty, one line, within the 140-character gate.
- No network, no dependencies, standard library only.
