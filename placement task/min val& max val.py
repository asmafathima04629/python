L1 = [10, 23, 13, 234, 5,64]
min_val = L1[0]
max_val = L1[0]
for num in L1:
    if num < min_val:
        min_val = num
    if num > max_val:
        max_val = num
print("Minimum:", min_val)
print("Maximum:", max_val)

