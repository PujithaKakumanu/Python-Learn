# Problem: Given a string, check whether all characters in the string are digits (0–9).

# Approach 1: Using Python Built-in Function
# Python provides the isdigit() method to check whether a string contains only digits.

s = input()
print(s.isdigit())

# Approach 2: Without Using Built-in Functions
# We will use a for loop and compare each character with the digit range from '0' to '9'.
# For ASCII digits:
# '0' = 48
# '1' = 49
# ...
# '9' = 57

s = input()
is_digit = True

for ch in s:
    if ch<'0' or ch >'9':
        is_digit = False
        break
if is_digit and s != "":
    print("String contains only digits")
else:
    print("String doesn't contains only digits")