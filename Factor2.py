#Accept number from user
num = int(input("Enter a number:"))

#print factors
print("Factors are:")
for i in range (1, num +1):
    if num % i == 0:
        print(i, end="")
