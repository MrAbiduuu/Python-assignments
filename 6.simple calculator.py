# Input two numbers and an operator (+, -, *, /).Use if-elif to perform the operation and print the result. Handle division by zero using conditions.

a,b=map(float,input("Enter two number: ").split())
op=input("Enter operation (+,-,*,/): ")

if(op=='+'):
    res=a+b
elif(op=='-'):
    res=a-b
elif(op=='*'):
    res=a*b
elif(op=='/'):
    if(b==0):
        print("Invalid input...")
    else:
        res=a/b
else:
    print("Invalid operator input...")
print(f"{a:.2f}{op}{b:.2f}={res:.2f}")