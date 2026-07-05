# Write a Python program that takes a temperature input in Celsius and converts it to Fahrenheit if the temperature is above 0°C,or to Kelvin if the temperature is below 0°C.

TempC=float(input("Enter Temperature (In celcius): "))

# c/5=(f-32)/9=(k-273)/5

TempF=(TempC*9/5)+32
TempK=(TempC+273)
if(TempC>0):
    print(f"Temperature in Fahrenheit: {TempF:.2f}")
elif(TempC<0):
    print(f"Temperature in Kelvin: {TempK:.2f}")
else:
    print("Temperature is 0 degree celcius")