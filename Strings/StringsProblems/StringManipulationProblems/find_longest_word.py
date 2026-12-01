# Problem: Given a sentence, find the longest word in that sentence.
# Approach 1: Using Python Built-in Functions
# We will use split() to separate the sentence into words 
# and max() with key=len to find the longest word.

s = input().strip()
res = max(s.split(), key = len)
print(res)

# Approach 2: Without Using Built-in Functions
# We will iterate through the sentence character by character and identify words manually.

s = input().strip()
logest = ""
current = ""

for ch in s:
    if ch != " ":
        current = current+ch
    else:
        if len(current) > len(logest):
            logest = current
        current = ""
if len(current) > len(logest):
    logest = current
print(logest)