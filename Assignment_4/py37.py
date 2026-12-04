# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 4 | Question 37: Global variables
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

count = 100  # global variable

def show():
    print("Inside function, count =", count)

show()
print("Outside function, count =", count)
