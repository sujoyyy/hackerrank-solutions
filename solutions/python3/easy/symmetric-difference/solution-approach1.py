# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/symmetric-difference/problem?isFullScreen=true
# Problem     Symmetric Difference
# Difficulty  Easy
# Subdomain   Sets
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-15, 10:06 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
# Read first set
m = int(input())
a = set(map(int, input().split()))

# Read second set
n = int(input())
b = set(map(int, input().split()))

# Find symmetric difference and sort it
result = sorted(a.symmetric_difference(b))  # or: sorted(a ^ b)

# Print each integer on a new line
for num in result:
    print(num)
