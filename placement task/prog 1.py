nums = []
for i in range(20):
    n = int(input("Enter number: "))
    nums.append(n)
for x in nums:
    if nums.count(x) > 1:
        print(x, "repeated", nums.count(x), "times")

