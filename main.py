"""Shortest Path Blitz — single-source shortest path solver.

Reads the single case file in /input, writes answers to /output.
Dijkstra (heapq) once per distinct query source, grouped queries,
early stop once every target of that source is settled.
Exact Python integers throughout; no floats, no stdin/stdout.
"""

import os
from heapq import heappush, heappop


def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Adjacency as flat linked lists: head[u] -> first edge index,
    # nxt[e] -> next edge from same u. Parallel edges kept as-is;
    # relaxation over all of them is exact.
    head = [-1] * n
    to = [0] * m
    wt = [0] * m
    nxt = [-1] * m
    maxw = 0
    p = 3
    for e in range(m):
        u = nums[p]
        v = nums[p + 1]
        w = nums[p + 2]
        p += 3
        to[e] = v
        wt[e] = w
        nxt[e] = head[u]
        head[u] = e
        if w > maxw:
            maxw = w

    # Group queries by source; within a source, by target (dedup pairs).
    # ans defaults to -1 (unreachable); s == t is 0 without any search.
    ans = [-1] * q
    by_src = {}
    for i in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        if s == t:
            ans[i] = 0
        else:
            tg = by_src.get(s)
            if tg is None:
                by_src[s] = {t: [i]}
            else:
                lst = tg.get(t)
                if lst is None:
                    tg[t] = [i]
                else:
                    lst.append(i)

    if by_src:
        dist = [0] * n
        seen = [0] * n
        tmark = [0] * n
        mark = 0
        if maxw <= 2:
            # Dial's algorithm: every edge weight is 0..2, so all queued
            # distances lie within [cur, cur+2] and 3 circular buckets
            # (indexed by distance mod 3) order extraction exactly.
            # No heap, no per-push tuples. Stale entries are skipped by
            # the dist check, exactly as in the heap version.
            nb = maxw + 1
            buckets = [[] for _ in range(nb)]
            for s, tg in by_src.items():
                mark += 1
                for t in tg:
                    tmark[t] = mark
                remaining = len(tg)
                dist[s] = 0
                seen[s] = mark
                buckets[0].append(s)
                queued = 1
                cur = 0
                while remaining and queued:
                    while not buckets[cur % nb]:
                        cur += 1
                    b = buckets[cur % nb]
                    while b:
                        u = b.pop()
                        queued -= 1
                        if dist[u] != cur:
                            continue
                        if tmark[u] == mark:
                            for i in tg[u]:
                                ans[i] = cur
                            remaining -= 1
                            if remaining == 0:
                                break
                        e = head[u]
                        while e != -1:
                            v = to[e]
                            nd = cur + wt[e]
                            if seen[v] != mark or nd < dist[v]:
                                dist[v] = nd
                                seen[v] = mark
                                buckets[nd % nb].append(v)
                                queued += 1
                            e = nxt[e]
                for b in buckets:
                    b.clear()
        else:
            push = heappush
            pop = heappop
            for s, tg in by_src.items():
                mark += 1
                for t in tg:
                    tmark[t] = mark
                remaining = len(tg)
                dist[s] = 0
                seen[s] = mark
                heap = [(0, s)]
                while heap:
                    d, u = pop(heap)
                    if d != dist[u]:
                        continue
                    if tmark[u] == mark:
                        for i in tg[u]:
                            ans[i] = d
                        remaining -= 1
                        if remaining == 0:
                            break
                    e = head[u]
                    while e != -1:
                        v = to[e]
                        nd = d + wt[e]
                        if seen[v] != mark or nd < dist[v]:
                            dist[v] = nd
                            seen[v] = mark
                            push(heap, (nd, v))
                        e = nxt[e]

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
