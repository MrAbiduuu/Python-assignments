# Write a Python program that takes the coordinates (x, y) of a point as input and prints out which quadrant it belongs to (1st, 2nd, 3rd, or 4th).

x,y = map(int,input("Enter points to see their quardant(x,y): ").split(","))
if(x>0 and y>0):
    print(x,y, "is in First quardant")
elif(x<0 and y>0):
    print(x,y, "is in Second quardant")
elif(x<0 and y<0):
    print(x,y, "is in Third quardant")
else:
    print(x,y, "is in Fourth quardant")