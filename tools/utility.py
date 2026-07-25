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