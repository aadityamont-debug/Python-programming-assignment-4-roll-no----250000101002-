# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 4 | Question 8: GCD and LCM
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

import math
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("GCD =", math.gcd(a, b))
print("LCM =", a * b // math.gcd(a, b), "| math.lcm =", math.lcm(a, b))
