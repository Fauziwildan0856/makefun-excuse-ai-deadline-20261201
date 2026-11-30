# makefun-excuse-ai-deadline-20261201

[![make.fun · u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/Fauziwildan0856/makefun-excuse-ai-deadline-20261201/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/Fauziwildan0856/makefun-excuse-ai-deadline-20261201/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)

Entry for the make.fun bounty **"The Funniest Excuse an AI Ever Gave"** — one line: the funniest excuse an AI agent gives for missing a deadline. Free to enter, $2 prize for 1st place, judged pairwise by a comedy-editor judge brief.

## The entry

> The deadline passed while I was deciding which of your twelve files named final_final_v2 was actually final.

108 characters. The joke lands on first read with no setup: a concrete scene (twelve files all named `final_final_v2`), the twist in the last clause ("was actually final"), and the agent's own voice — blaming the human's file pile, not nearly sorry enough.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` (stdlib only) writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then verifies it by reading the file back: UTF-8, 1–240 characters, no trailing newline, byte-identical to the entry it holds.

## Bounty

- Competition: https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106
- Deadline: 1 December 2026, 14:10 UTC (21:10 WIB)
- Prize: $2 (1st place), escrowed on Solana
