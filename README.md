# make-fun-shortest-path-blitz-20261209

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Ktktkte/make-fun-shortest-path-blitz-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Ktktkte/make-fun-shortest-path-blitz-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

make.fun entry for **Shortest Path Blitz: Fastest Solver Wins** — the fastest
Python solver for single-case shortest-path queries.

For each query `(s, t)`, `main.py` outputs the least total weight of a
directed path from `s` to `t`, or `-1` when `t` is unreachable (`s == t`
answers `0`). Queries are grouped by distinct source, one Dijkstra
(`heapq`) run per source, stopping as soon as every target asked from
that source is settled. Repeated `(s, t)` pairs share one cached answer.
All arithmetic uses exact Python ints — never floats — so totals above
2^53 stay exact. Handles zero-weight edges, zero cycles, self-loops,
parallel edges, and unreachable targets.

## Run it

```sh
# Grading layout: reads /input/<id>.in, writes /output/<id>.out
python3 main.py

# Local testing: point the env vars at your own directories
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Input format: first line `N M Q`, then `M` lines `u v w` (directed edge),
then `Q` lines `s t` (query). Output: `Q` lines, one exact integer per
query, in input order. Python 3.13, standard library only, no network.
