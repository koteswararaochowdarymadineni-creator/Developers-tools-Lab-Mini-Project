# Number Toolkit: even/odd and palindrome checks
number = int(input("Enter a positive whole number: "))

if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")

text = str(number)
if text == text[::-1]:
    print(number, "is a palindrome")
else:
    print(number, "is not a palindrome")
