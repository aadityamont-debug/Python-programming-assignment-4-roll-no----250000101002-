# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 4 | Question 14: Function: square and cube
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def square_cube(n):
    return n ** 2, n ** 3

sq, cu = square_cube(4)
print("Square =", sq, "| Cube =", cu)
