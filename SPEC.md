# Shortest Path Blitz — SPEC

Entry for make.fun bounty
`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`
($2 pool, fee $0, deadline 2026-12-13 06:00 WIB).

## Program

`main.py` at the repository root, Python 3.13, standard library only,
no network. Run once per test case.

- Reads the single case file in `/input` (`/input/<id>.in`).
- Writes answers to `/output/<id>.out`.
- Standard input is closed and standard output is not read; the program
  never uses either.

## Input format

- Line 1: `N M Q`.
- Next M lines: `u v w` — a directed edge u -> v of weight w.
- Next Q lines: `s t` — a query.
- Nodes are 0..N-1. Weights are integers, 0 <= w <= 10^12.
- Parallel edges, self-loops and weight-0 edges (including 0-cycles)
  are allowed. Queries may repeat; s may equal t.

Bounds: N <= 25,000, M <= 60,000, Q <= 50,000, reach <= 160,000.

## Output format

Q lines, one per query in input order: the exact minimum total weight
as a decimal integer, or `-1` when t is unreachable from s.
`s == t` answers `0`. Totals can exceed 2^53 (up to ~10^16), so all
arithmetic is exact Python integer arithmetic — never floats.

## Algorithm

Dijkstra once per distinct query source, with two engines:

1. Fast I/O: read the whole file at once, `map(int, data.split())`.
2. Adjacency as flat linked lists (`head` / `to` / `wt` / `nxt`) — no
   per-edge tuples, no per-source O(N) allocation. Distances live in
   one reused list guarded by a per-source stamp array, so a source
   only touches the nodes it reaches. Targets are marked in a second
   stamp array, so the per-pop target test is a list index, not a
   dict lookup.
3. Queries grouped by source, then by target: repeated (s, t) pairs
   are answered once. `s == t` is answered 0 with no search.
4. Per source, the search stops the moment every target of that
   source is settled. A node is only settled on extraction, never on
   first reach; all parallel edges are relaxed, including weight 0;
   unreachable targets keep `-1`.
5. Engine choice by the largest edge weight (tracked while parsing):
   - `maxw <= 2`: Dial's algorithm with `maxw + 1` circular buckets
     (index = distance mod (maxw + 1)). All queued distances lie in
     `[cur, cur + maxw]`, so residues are unique and extraction is in
     exact non-decreasing order — no heap, no per-push tuples.
   - otherwise: Dijkstra with a binary heap (`heapq`).
   Both engines use exact integers and the same stale-entry rule
   (a node is only relaxed on strict improvement, so an equal-distance
   re-push is impossible).
6. Output is joined once and written in a single write.

## Layout

- `main.py` — the solver (the entry).
- `SPEC.md` — this file.
- `README.md` — badges and bounty link.
- `LICENSE` — MIT (written by `makefun init`).
