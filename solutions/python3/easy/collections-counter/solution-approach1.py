# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/collections-counter/problem?isFullScreen=true
# Problem     collections.Counter()
# Difficulty  Easy
# Subdomain   Collections
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 09:31 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import Counter

# Read the number of shoes (X)
num_shoes = int(input())

# Read the list of shoe sizes and store their counts in a Counter dictionary
inventory = Counter(map(int, input().split()))

# Read the number of customers (N)
num_customers = int(input())

total_earnings = 0

# Process each customer's desired shoe size and offer price
for _ in range(num_customers):
    size, price = map(int, input().split())
    
    # Check if the desired size is currently in stock
    if inventory[size] > 0:
        total_earnings += price
        inventory[size] -= 1  # Decrement the stock count by 1

print(total_earnings)
