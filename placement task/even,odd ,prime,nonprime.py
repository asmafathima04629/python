even = []
odd = []
prime = []
not_prime = []
for num in range(100, 201):
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)
for i in range(2, num):
    if num % i == 0:
        not_prime.append(num)
        break
    else:
        prime.append(num)
print("Even numbers:",even, "Count:", len(even))
print("Odd numbers:", odd, "Count:", len(odd))
print("Prime numbers:", prime, "Count:", len(prime))
print("Not Prime numbers:", not_prime, "Count:", len(not_prime))
