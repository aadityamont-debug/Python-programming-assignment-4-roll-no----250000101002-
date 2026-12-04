# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 4 | Question 38: Local vs global, same name
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

x = "global"

def func():
    x = "local"
    print("Inside function :", x)

func()
print("Outside function:", x)
