n = int(input("Enter building floors: "))
print("Egg quantity is 2")

for i in range(n):
    if i*(i+1) >= 2*n:
        m = i
        break

print(m)    