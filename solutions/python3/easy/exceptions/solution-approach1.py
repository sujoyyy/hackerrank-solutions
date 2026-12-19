# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/exceptions/problem?isFullScreen=true
# Problem     Exceptions
# Difficulty  Easy
# Subdomain   Errors and Exceptions
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-19, 07:44 p.m.
# ──────────────────────────────────────────────────

t = int(input())

for _ in range(t):
  try:
    a, b = input().split()
    print(int(a) // int(b))
  except ZeroDivisionError:
    print("Error Code: integer division or modulo by zero")
  except ValueError as e:
    print("Error Code:", e)
