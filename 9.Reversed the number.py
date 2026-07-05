# Write a Python program that takes an integer input from the user and prints its reverse using a while loop.

num=int(input("Enter a number: "))
tnum=num
rev_num=0

while tnum!=0:
    digit = tnum%10
    rev_num = rev_num*10 + digit
    tnum//=10

print(f"Reversed of {num} is {rev_num}")