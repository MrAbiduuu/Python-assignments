# Write a Python program that takes a person's age as input and prints out whether they are an infant (0-1), toddler (2-3), child (4-12), teenager (13-19), adult (20+).

age= int(input("Enter persons age: "))

if(age>0):
    if(age<2):
        print("This person is an Infant")
    elif(age>=2 and age<=3):
        print("This person is a Toddler")
    elif(age>=4 and age<=12):
        print("This person is a Child")
    elif(age>=13 and age<=19):
        print("This person is a Teenager")
    elif(age>=20 and age<=55):
        print("This person is an Adult")
    else:
        print("This person is Old")
else:
    print("Invalid input! age can't be negative...\a")