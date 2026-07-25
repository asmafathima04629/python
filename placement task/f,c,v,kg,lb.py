def is_even(n):
    return n % 2 == 0
def is_odd(n):
    return n % 2 != 0
def find_max(lst):
    return max(lst)
def find_min(lst):
    return min(lst)
def average(lst):
    return sum(lst) / len(lst)
def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32
def count_vowels(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")
def reverse_string(s):
    return s[::-1]
def kg_to_pounds(kg):
    return kg * 2.20462
def pounds_to_kg(lb):
    return lb / 2.20462

import utility

num = 10
lst = [3, 8, 1]
temp_f = 98.6
temp_c = 37
text = "Hello World"
word = "Python"
kg = 50
lb = 110

if is_even(num):
    print(num, "is Even")
else:
    print(num, "is Odd")

if is_odd(7):
    print("7 is Odd")

if lst:
    print("Max:", find_max(lst))
    print("Min:", find_min(lst))
    print("Average:", average(lst))

if temp_f:
    print("F to C:", fahrenheit_to_celsius(temp_f))

if temp_c:
    print("C to F:", celsius_to_fahrenheit(temp_c))

if text:
    print("Vowels:", count_vowels(text))

if word:
    print("Reverse:", reverse_string(word))

if kg > 0:
    print("Kg to Pounds:", kg_to_pounds(kg))

if lb > 0:
    print("Pounds to Kg:", pounds_to_kg(lb))
