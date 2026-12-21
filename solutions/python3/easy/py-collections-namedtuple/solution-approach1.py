# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/py-collections-namedtuple/problem?isFullScreen=true
# Problem     Collections.namedtuple()
# Difficulty  Easy
# Subdomain   Collections
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-21, 07:42 p.m.
# ──────────────────────────────────────────────────

from collections import namedtuple

n, Student = int(input()), namedtuple('Student', input().split())
print(f"{sum(int(Student(*input().split()).MARKS) for _ in range(n)) / n:.2f}")
