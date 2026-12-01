# Problem: Given a sentence, reverse the order of words without reversing the individual words.

# Approach 1: Using Python built-in functions
# We will use split(), slicing and join().

s=input()
words=s.split()
reversed_words = words[::-1]
print(" ".join(reversed_words))

# Approach 2: Without using built-in functions
s = input()
word = ""
result = ""

for ch in range(len(s)):
    if s[ch] != " ":
        word = word + s[ch]
    else:
        result = word + " " + result
        word = ""
result = word +" "+ result
print(result.strip())