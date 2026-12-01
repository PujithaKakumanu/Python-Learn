# Problem: Given a string, replace all spaces with hyphens (-).
# 1. Using Python built-in function
# We can use the replace() method.

s= input()
result = s.strip()
print(result.replace(" ","-"))


# Approach 2: Without Using Built-in Functions
s = input().strip()
result = ""
for ch in s:
    if ch == " ":
        result += "-"
    else:
        result+=ch
print(result)
