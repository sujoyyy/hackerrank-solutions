# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/defaultdict-tutorial/problem?isFullScreen=true
# Problem     DefaultDict Tutorial
# Difficulty  Easy
# Subdomain   Collections
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-16, 09:42 p.m.
# ──────────────────────────────────────────────────

from collections import defaultdict

n, m = map(int, input().split())
d = defaultdict(list)

for i in range(1, n + 1):
    d[input()].append(i)

for _ in range(m):
    word = input()
    if word in d:
        print(*d[word])
    else:
        print(-1)
