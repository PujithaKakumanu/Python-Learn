# Problem: Given a sentence, find the shortest word in that sentence.
# Approach 1: Using Python Built-in Functions
# We will use split() and min() with key=len

s = input().strip()
result = min(s.split(),key = len)
print(result)

# Approach 2: Without Using Built-in Functions
# We will iterate through the sentence character by character and identify the shortest word manually.
s = input().strip()
smallest = ""
current = ""

for ch in s:
    if ch != " ":
        current = current+ch
    else:
        if smallest == "" or len(current)<len(smallest):
            smallest = current
        current = ""
# current is an empty string.
if(current!=""):
    if smallest == "" or len(current)<len(smallest):
        smallest = current
print(smallest)