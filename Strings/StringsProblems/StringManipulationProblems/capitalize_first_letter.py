# Problem: Given a sentence, capitalize the first letter of every word while keeping the remaining letters unchanged.

# Approach 1: Using Python built-in functions
# We can use:
# title() – capitalizes the first letter of each word.
# Alternatively, split(), capitalize() and join().

s = input()
print(s.title())

s = input()
words = s.split()
result=[]
for word in words:
    result.append(word.capitalize())
print(" ".join(result))

# Approach 2: Without using built-in functions
s = input()
res = ""
for ch in range(len(s)):
    if ch == 0 or s[ch - 1]==" ":
        res = res + s[ch].upper()
    else:
        res = res + s[ch]
print(res)


