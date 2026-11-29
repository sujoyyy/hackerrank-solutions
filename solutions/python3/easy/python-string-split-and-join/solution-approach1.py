# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/python-string-split-and-join/problem?isFullScreen=true
# Problem     String Split and Join
# Difficulty  Easy
# Subdomain   Strings
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-11-29, 11:56 p.m.
# ──────────────────────────────────────────────────

def split_and_join(line):
    words = line.split(" ")
    return "-".join(words)
