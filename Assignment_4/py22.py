# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 4 | Question 22: Function: largest element
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def largest(lst):
    big = lst[0]
    for x in lst:
        if x > big:
            big = x
    return big

print("Largest =", largest([12, 98, 34, 76]))
