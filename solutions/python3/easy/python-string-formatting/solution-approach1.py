# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/python-string-formatting/problem?isFullScreen=true
# Problem     String Formatting
# Difficulty  Easy
# Subdomain   Strings
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 09:43 p.m.
# ──────────────────────────────────────────────────

def print_formatted(number):
    width = len(f"{number:b}")
    for i in range(1, number + 1):
        print(f"{i:>{width}} {i:>{width}o} {i:>{width}X} {i:>{width}b}")

