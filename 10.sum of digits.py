# Write a Python program that takes an integer input from the user and calculates the sum of its digits using a while loop.

num = int(input("Enter a number :"))
tnum=num
SumOfDigit=0
while tnum!=0:
    digit=tnum%10
    SumOfDigit+=digit
    tnum//=10

print(f"The sum of digits of {num} is {SumOfDigit}")