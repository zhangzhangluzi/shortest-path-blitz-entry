#!/usr/bin/env python3.13
"""Shortest Path Blitz solver.

Groups queries by source and runs one early-exit Dijkstra (binary heap) per
distinct source. Exact integer arithmetic (no floats). Answers for repeated
(s, t) pairs are computed once and reused.
"""

import heapq
import os
import sys
from collections import defaultdict


def solve(data: bytes) -> str:
    nums = list(map(int, data.split()))
    pos = 0
    N = nums[pos]; pos += 1
    M = nums[pos]; pos += 1
    Q = nums[pos]; pos += 1

    adj = [[] for _ in range(N)]
    for _ in range(M):
        u = nums[pos]; v = nums[pos + 1]; w = nums[pos + 2]
        pos += 3
        adj[u].append((v, w))

    queries = []
    for _ in range(Q):
        s = nums[pos]; t = nums[pos + 1]
        pos += 2
        queries.append((s, t))

    # Group queries by source; cache per (source, target) implicitly.
    by_src = defaultdict(list)
    for idx, (s, t) in enumerate(queries):
        by_src[s].append((t, idx))

    ans = [None] * Q

    # Reusable arrays stamped per source so we never reallocate O(N) per search.
    dist = [0] * (N + 1)
    vis = [0] * (N + 1)      # discovery stamp
    done = [0] * (N + 1)     # settled stamp
    visit_stamp = 0
    settled_stamp = 0

    heappush = heapq.heappush
    heappop = heapq.heappop
    adj_l = adj

    for s, items in by_src.items():
        # Pre-answer s == t (empty path) and exclude from the search targets.
        targets = set()
        for t, idx in items:
            if s == t:
                ans[idx] = 0
            else:
                targets.add(t)

        need = len(targets)
        if need == 0:
            continue

        visit_stamp += 1
        settled_stamp += 1
        heap = [(0, s)]
        dist[s] = 0
        vis[s] = visit_stamp

        results = {}
        # done-stamp check alone rejects stale entries: the first pop of a node
        # is always its final distance (heap pops smallest first).
        while heap and len(results) < need:
            d, u = heappop(heap)
            if done[u] == settled_stamp:
                continue
            done[u] = settled_stamp  # settle u with final distance d
            if u in targets:
                results[u] = d
            for v, w in adj_l[u]:
                nd = d + w
                if vis[v] != visit_stamp or nd < dist[v]:
                    dist[v] = nd
                    vis[v] = visit_stamp
                    heappush(heap, (nd, v))

        for t, idx in items:
            if s == t:
                continue  # already 0
            ans[idx] = results.get(t, -1)

    out = "".join(str(a) + "\n" for a in ans)
    return out


def main() -> int:
    args = sys.argv[1:]
    if len(args) == 0:
        in_dir, out_dir = "/input", "/output"
    elif len(args) == 2:
        in_dir, out_dir = args[0], args[1]
    else:
        sys.stderr.write("usage: main.py [in_dir out_dir]\n")
        return 2

    in_files = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    if not in_files:
        sys.stderr.write("no .in file found in %s\n" % in_dir)
        return 1
    in_file = in_files[0]
    in_path = os.path.join(in_dir, in_file)
    base = in_file[:-3]
    out_path = os.path.join(out_dir, base + ".out")

    os.makedirs(out_dir, exist_ok=True)
    with open(in_path, "rb") as f:
        data = f.read()
    out_text = solve(data)
    with open(out_path, "w") as f:
        f.write(out_text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
