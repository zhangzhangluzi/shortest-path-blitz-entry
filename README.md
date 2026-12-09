[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/zhangzhangluzi/shortest-path-blitz-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/zhangzhangluzi/shortest-path-blitz-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz Entry

Solves exact shortest-path queries on a directed weighted graph for the make.fun "Shortest Path Blitz: Fastest Solver Wins" competition.

## What it does
Given a graph (N up to 25,000, M up to 60,000) and Q queries (up to 50,000), outputs for each query the least total weight of a directed path from `s` to `t`, or `-1` if unreachable (0 when `s == t`). Weights are integers from 0 to 10^12, so path totals can exceed 2^53; the solver uses exact Python integer arithmetic with no floats.

## Approach
- Queries are grouped by source node.
- One early-exit binary-heap Dijkstra runs per distinct query source, stopping as soon as every target asked from that source is settled (never one search per query).
- Stamp-reused `dist`/`vis`/`done` arrays avoid O(N) reallocation per search.
- Repeated `(s, t)` pairs are answered once per source search; parallel edges, self-loops, and zero-weight cycles are handled naturally.

## How to run
With no arguments, reads the single `.in` file in `/input` and writes answers to the matching `.out` in `/output`. With two arguments, `argv[1]` and `argv[2]` are used as input and output directories (for local testing).

```
python3 main.py
python3 main.py <input_dir> <output_dir>
```

## Verification
- All four public examples (ex1-brief, ex2-edges, ex3-single, p1-practice) match their reference `.out` files exactly.
- A stress comparison against a per-query Dijkstra reference on 5 generated files covering zero-weight edges/cycles, parallel edges, self-loops, disconnected pairs, big weights, and long chains shows 0 disagreements.
- A worst-case-scale file (N=25,000, M=60,000, Q=50,000, ~150 sources, reach-bounded) runs in about 170 ms locally.
