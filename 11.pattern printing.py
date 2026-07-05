# 1
# 22
# 333
# 4444
# 55555
# Print this pattern

n = int (input("Enter rows number to print pattern: "))

for i in range(n+1):
    for j in range(i):
        print(i,end="")
    print("\n")
