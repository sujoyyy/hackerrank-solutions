# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/the-minion-game/problem?isFullScreen=true
# Problem     The Minion Game
# Difficulty  Medium
# Subdomain   Strings
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-06, 07:10 p.m.
# ──────────────────────────────────────────────────

def minion_game(string):
    vowels ="AEIOU"
    kevins_score =  0
    stuarts_score = 0
    length = len(string)
    
    for i in range(length):
        if string[i] in vowels:
            kevins_score += length - i
        else:
            stuarts_score += length - i
    
    if kevins_score > stuarts_score :
        print(f"Kevin {kevins_score}")
    elif stuarts_score > kevins_score :
        print(f"Stuart {stuarts_score}")
    else:
        print("Draw")
        
            
        

