# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/calendar-module/problem?isFullScreen=true
# Problem     Calendar Module
# Difficulty  Easy
# Subdomain   Date and Time
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-17, 09:47 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
import calendar

month, day, year = map(int, input().split())
day_index = calendar.weekday(year, month, day)
print(calendar.day_name[day_index].upper())
