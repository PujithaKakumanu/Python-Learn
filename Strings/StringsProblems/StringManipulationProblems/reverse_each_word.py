# Problem: Given a sentence, reverse each individual word without changing the order of the words.

# Approach 1: Using Python Built-in Functions
# We can use:
# split() – to separate the sentence into words.
# Slicing [::-1] – to reverse each word.
# join() – to combine the reversed words.

s = input()
words = s.split()
reverse_words=[]

for word in words:
    reverse_words.append(word[::-1])
print(" ".join(reverse_words))


# Approach 2: Without Using Built-in Functions
# We will reverse each word manually using loops.

s = input()
word = ""
result = ""

for ch in range(len(s)):
    if s[ch] != " ":
        word = s[ch]+word
    else:
        result = result + word + " "
        word = ""
result = result + word
print(result)