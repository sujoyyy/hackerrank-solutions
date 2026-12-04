# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/alphabet-rangoli/problem?isFullScreen=true
# Problem     Alphabet Rangoli
# Difficulty  Easy
# Subdomain   Strings
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 09:48 p.m.
# ──────────────────────────────────────────────────

import string
def print_rangoli(size):
    alpha = string.ascii_lowercase[:size]
    width = 4 * size - 3
    lines = []

    for i in range(size - 1, -1, -1):
        left = alpha[i+1:][::-1]
        right = alpha[i:]
        row = "-".join(left + right).center(width, "-")
        lines.append(row)

    # Top half + mirrored bottom half (excluding the middle row)
    full_rangoli = lines + lines[:-1][::-1]
    print("\n".join(full_rangoli))

