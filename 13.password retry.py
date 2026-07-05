# Predefined password. Let user try until correct or after 3 failed attempts show "Account locked"

pin=int(input("Enter a PIN to set password: ").type("*"))

print("Account created successfully!\n")



for i in range(3):
    Pin=int(input("Enter your PIN to log-in: "))
    if(Pin==pin):
        print("Logged in successfully")
        break
    elif(i==0):
        print("PIN is incorrect! Try again")
    elif(i==1):
        print("You have 1 attempt left")
    else:
        print("Account locked... \nRESET PASSWORD?")
        break
