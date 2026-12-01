# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/find-a-string/problem?isFullScreen=true
# Problem     Find a string
# Difficulty  Easy
# Subdomain   Strings
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-01, 08:14 p.m.
# ──────────────────────────────────────────────────

def count_substring(string, sub_string):
    count = 0
    sub_len = len(sub_string)
    
    # Loop through every possible starting index for the substring
    for i in range(len(string) - sub_len + 1):
        # Check if the slice matches the sub_string
        if string[i : i + sub_len] == sub_string:
            count += 1
            
    return count

