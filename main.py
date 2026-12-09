"""Shortest Path Blitz — fastest solver (make.fun entry).

Reads one case file from the input directory (default /input, or
$MAKEFUN_INPUT_DIR) and writes one answer per query to the output
directory (default /output, or $MAKEFUN_OUTPUT_DIR), same file id.

For each query (s, t): the least total weight of a directed path from
s to t, or -1 when t is unreachable. s == t answers 0.

Method: group queries by distinct source, run Dijkstra (heapq) once
per source, and stop each search as soon as every target asked from
that source is settled. Repeated (s, t) pairs share one cached answer.
Answers are exact Python ints (never floats), so totals above 2**53
stay exact. Input is parsed in one pass as bytes -> ints.
"""

import os
from heapq import heappop, heappush


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    case = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, case), "rb") as f:
        it = iter(map(int, f.read().split()))

    n = next(it)
    m = next(it)
    q = next(it)

    # Adjacency: list of lists of (neighbour, weight). Parallel edges are
    # all kept; Dijkstra picks the lightest use. Zero-weight edges and
    # self-loops are kept as-is.
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group queries by source; within a source, group indices by target
    # so a repeated (s, t) pair is answered once.
    # by_source: s -> {t: [query indices]}
    by_source = {}
    for i in range(q):
        s = next(it)
        t = next(it)
        per_src = by_source.get(s)
        if per_src is None:
            by_source[s] = {t: [i]}
        else:
            lst = per_src.get(t)
            if lst is None:
                per_src[t] = [i]
            else:
                lst.append(i)

    answers = [-1] * q
    INF = float("inf")
    heappop_ = heappop
    heappush_ = heappush

    for s, targets in by_source.items():
        # s == t is 0 without any search.
        same = targets.pop(s, None)
        if same is not None:
            for i in same:
                answers[i] = 0
        if not targets:
            continue

        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        settled = 0
        needed = len(targets)
        while heap:
            d, u = heappop_(heap)
            if d != dist[u]:
                continue  # stale heap entry
            idxs = targets.get(u)
            if idxs is not None:
                for i in idxs:
                    answers[i] = d
                settled += 1
                if settled == needed:
                    break  # every target for this source is settled
            adj_u = adj[u]
            for v, w in adj_u:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush_(heap, (nd, v))

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, case[:-3] + ".out")
    with open(out_path, "w") as f:
        f.write("\n".join(map(str, answers)))
        f.write("\n")


if __name__ == "__main__":
    main()
