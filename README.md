# Shortest Path Blitz — Fastest Solver

[![Bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ASEP9929/makefun-shortest-path-blitz-01/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ASEP9929/makefun-shortest-path-blitz-01/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) — a Python 3.13 single-source shortest path solver for large sparse directed graphs.

## How it works

`main.py` (stdlib only, no network) reads one case from `/input/<id>.in`
and writes one answer per query to `/output/<id>.out`:

- **Dijkstra per distinct source** (`heapq`), queries grouped by source
  and then by target, so repeated pairs are solved once.
- **Early stop** as soon as every target of a source is settled.
- **Exact integers** throughout — path totals can pass 2^53 (~10^16),
  so no floats anywhere.
- **Fast I/O and flat adjacency** (linked `head`/`to`/`wt`/`nxt` arrays,
  no per-edge tuples), plus a stamp-guarded distance array so each
  source allocates nothing O(N) fresh.
- Handles parallel edges, self-loops, weight-0 edges and 0-cycles,
  unreachable targets (`-1`), and `s == t` (`0`).

See [SPEC.md](SPEC.md) for the full specification.
