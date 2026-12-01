# Problem statement: 
# Given two strings s1 and s2, 
# check whether s2 is a rotation of s1.
# A string is a rotation of another string if we can move some characters 
# from the beginning to the end (or vice versa) without changing the character order.

# Approach 1: Using Python built-in functions

# Logic:
# If two strings are rotations of each other:
# Their lengths must be equal.
# Concatenating the first string with itself should contain the second string.

s1 = input()
s2 = input()

if len(s1)!=len(s2) :
    print("No s2 is not a rotation of s1")
if s2 in (s1+s1) :
    print("Yes s2 is a rotation of s1")
else:
    print("No s2 is not a rotation of s1")


# Approach 2: Without Using Built-in Functions
# Logic:
# Check whether both strings have the same length.
# Try every possible rotation position.
# Compare each character of s2 with the corresponding rotated character of s1.
# If all characters match, return True.
# Otherwise, return False.


s1 = input()
s2 = input()
n, m = 0, 0

for ch in s1:
    n += 1

for ch in s2:
    m += 1

if n != m:
    print("No, s2 is not a rotation of s1")

else:
    found = False

    for i in range(n):
        match = True

        for j in range(n):
            if s1[(i+j) % n] != s2[j]:
                match = False
                break

        if match:
            print("Yes, s2 is a rotation of s1")
            found = True
            break

    if not found:
        print("No, s2 is not a rotation of s1")
