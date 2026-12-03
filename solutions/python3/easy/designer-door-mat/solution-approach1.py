# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/designer-door-mat/problem?isFullScreen=true
# Problem     Designer Door Mat
# Difficulty  Easy
# Subdomain   Strings
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 10:38 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
# Read N and M from standard input
N, M = map(int, input().split())

# Top half of the door mat
for i in range(1, N, 2):
    print(('.|.' * i).center(M, '-'))

# Middle row with 'WELCOME'
print('WELCOME'.center(M, '-'))

# Bottom half of the door mat (reverse of the top half)
for i in range(N - 2, 0, -2):
    print(('.|.' * i).center(M, '-'))
