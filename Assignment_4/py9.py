# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 4 | Question 9: sin, cos, tan
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

import math
angle = float(input("Enter angle in degrees: "))
rad = math.radians(angle)
print("sin =", round(math.sin(rad), 4))
print("cos =", round(math.cos(rad), 4))
print("tan =", round(math.tan(rad), 4))
