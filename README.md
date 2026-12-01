# makefun-checkers-engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/lacolavietnam/makefun-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/lacolavietnam/makefun-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)

A checkers engine in under 4,096 bytes of Python standard library, written for the make.fun bounty "The strongest checkers engine in 4 KB of Python". It plays English draughts through the env over HTTP: deterministic fixed-node alpha-beta search with iterative deepening, a transposition table, capture-only quiescence, capture-first move ordering, and a material plus piece-square evaluation. No clock, no randomness, no model calls.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 -P -s main.py
```

Entered on [make.fun](https://make.fun/?ref=42vdntea&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards
