# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 4 | Question 31: Default arguments
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def greet(name, msg="Good Morning"):
    print(f"{msg}, {name}!")

greet(NAME)
greet(NAME, "Good Evening")
