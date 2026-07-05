# Write a Python program that takes an integer input from the user and checks if it is an Armstrong number (a number that is equal to the sum of its own digits raised to the power of the number of digits) using a for loop.

num=(input("Enter a number to check if its armstrong or not : "))
len=len(num)
num= int(num)
tnum=num
sum=0
for i in range(len):
    rem=tnum%10
    sum+=pow(rem,len)
    tnum//=10

if(sum==num):
    print("armstrong number")
else:
    print("Not armstrong number")