# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 4 | Question 17: Function: factorial
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

print("5! =", factorial(5))
print("0! =", factorial(0))
