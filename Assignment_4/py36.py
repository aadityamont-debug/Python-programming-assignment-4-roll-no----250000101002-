# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 4 | Question 36: Local variables
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def demo():
    x = 10  # local variable
    print("Inside function, x =", x)

demo()
try:
    print(x)
except NameError as e:
    print("Outside function ->", e)
