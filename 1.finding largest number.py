# Write a Python program that takes three numbers as input and prints out the largest among them.

a,b,c=map(int,input("Enter three numbers: ").split(" "))
max=0
if(a>b):
    max=a
elif(b>c):
    max=b
else:
    max=c

print("Max number is ", max)