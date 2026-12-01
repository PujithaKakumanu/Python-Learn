# Problem: Remove Consecutive Duplicate Characters
# Approach 1: Using Python Built-in Functions

# use itertools.groupby() to group consecutive identical characters.
# char takes the first character of each group.
# We ignore group.
# join() combines all selected characters into one string.

from itertools import groupby
s = input()
result = ''.join(ch for ch, group in groupby(s))
print(result)

# Using zip() and join()
s = input()

if not s:
    result = ""
else:
    result = s[0]
    for prev,curr in zip(s,s[1:]):
        if prev != curr:
            result += curr

print(result)

# Approach 2: Without Using Built-in Functions
s = input()

result = ""
for i in range(len(s)):
    if i == 0 or s[i] != s[i-1]:
        result += s[i]
print(result)

