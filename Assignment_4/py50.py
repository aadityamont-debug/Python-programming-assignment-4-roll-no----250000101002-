# ------------------------------------------------------------
# Name    : Aaditya
# Roll No : 250000101002
# Assignment 4 | Question 50: Package with two modules
# ------------------------------------------------------------
NAME = "Aaditya"
ROLL_NO = "250000101002"
print(f"[{NAME} | Roll No: {ROLL_NO}]\n")

from mypackage.arithmetic import add, multiply
from mypackage.strings import shout, count_words
print("add(5, 3)      =", add(5, 3))
print("multiply(5, 3) =", multiply(5, 3))
print(shout("hello python"))
print("Words =", count_words("package with two modules"))
