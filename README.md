# Tiny checkers engine (4 KB)

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/FandeadAlter/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/FandeadAlter/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python (standard library only)
for the [make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026"](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: negamax with alpha-beta pruning, a
transposition table, quiescence search over forced captures, and a
material + piece-square evaluation. It plays up to 24 games against the
house ladder through the env at `MAKEFUN_ENV_URL`, searching to a fixed
depth with a fixed node budget per move (never a clock), so every trial
replays deterministically.
