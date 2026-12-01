# Problem: Given a string, remove all special characters and return a string containing only letters and numbers.

# 1. Using Python built-in functions
# We can use:
# isalnum() – checks whether a character is a letter or number.
# join() – joins characters into a string.

s = input()
result = ""
for ch in s:
    if ch == " " or ch.isalnum():
        result = result + ch
print(result)

# 2. Without using built-in functions
# Here, we will avoid methods such as isalnum() and join().
# We will use ASCII values to identify letters and numbers.

s = input()
result = ""
for ch in s:
    if 'a' <= ch <= 'z' or 'A' <= ch <= 'Z' or '0' <= ch <= '9' or ch  == ' ':
        result = result+ch
print(result)
