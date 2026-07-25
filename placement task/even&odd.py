L1 = [10, 23, 13, 234, 5, 64]
even= []
odd= []
for num in L1:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)
print("Even numbers:", even)
print("Odd numbers:", odd)
