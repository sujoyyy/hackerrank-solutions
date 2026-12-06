# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/merge-the-tools/problem?isFullScreen=true
# Problem     Merge the Tools!
# Difficulty  Medium
# Subdomain   Strings
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-06, 07:23 p.m.
# ──────────────────────────────────────────────────

def merge_the_tools(string, k):
    for i in range(0, len(string), k):
        chunk = string[i : i + k]
        print("".join(dict.fromkeys(chunk)))

