from tools.utility import (
    is_even,is_odd,get_max,get_min,average,fahrenheit_to_celsius,
    celsius_to_fahrenheit,count_vowels,reverse_string,kg_to_pounds,pounds_to_kg h
)

num = int(input("Enter a number: "))
if utility.is_even(num):
    print(num, "is Even")
else:
    print(num, "is Odd")

lst = list(map(int, input("Enter numbers separated by space: ").split()))
if lst:
    print("Max:", utility.find_max(lst))
    print("Min:", utility.find_min(lst))
    print("Average:", utility.average(lst))

temp_f = float(input("Enter temperature in Fahrenheit: "))
print("F to C:", utility.fahrenheit_to_celsius(temp_f))

temp_c = float(input("Enter temperature in Celsius: "))
print("C to F:", utility.celsius_to_fahrenheit(temp_c))

text = input("Enter a string: ")
if text:
    print("Vowels:", utility.count_vowels(text))

word = input("Enter a word to reverse: ")
if word:
    print("Reverse:", utility.reverse_string(word))

kg = float(input("Enter weight in Kg: "))
if kg > 0:
    print("Kg to Pounds:", utility.kg_to_pounds(kg))

lb = float(input("Enter weight in Pounds: "))
if lb > 0:
    print("Pounds to Kg:", utility.pounds_to_kg(lb))