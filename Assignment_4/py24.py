# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 4 | Question 24: Function: count vowels
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def count_vowels(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")

print("Vowels in 'Programming' =", count_vowels("Programming"))
