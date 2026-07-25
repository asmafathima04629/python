a, b = map(int,input("Enter two numbers: ").split())
for i in range(1, 101):
    if i % a == 0 and i % b == 0:
        print(i)

