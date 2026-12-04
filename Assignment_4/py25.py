# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 4 | Question 25: Function: string length without len()
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def string_length(s):
    count = 0
    for _ in s:
        count += 1
    return count

print("Length of 'Python Programming' =", string_length("Python Programming"))
