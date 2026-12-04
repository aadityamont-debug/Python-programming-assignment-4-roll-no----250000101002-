# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 4 | Question 19: Function: palindrome string
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

for w in ("madam", "Python", "Nurses run"):
    print(w, "->", is_palindrome(w))
