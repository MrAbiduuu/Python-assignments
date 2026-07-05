hidden_num=1909
u_num=0
count=0
while u_num!=hidden_num:
    u_num=int(input("Guess the lucky number (1-2000): "))
    if(u_num>hidden_num):
        print("Too High... Try lower")
    elif(u_num<hidden_num):
        print("Too Low... Try Higher")
    else:
        break
    count+=1

print(f"Guessed successfully in {count+1} attempts")
