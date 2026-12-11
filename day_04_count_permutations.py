from math import factorial
from collections import Counter

def count_permutations(s):
    total = factorial(len(s))
    for count in Counter(s).values():
        total //= factorial(count)
    return total

print(count_permutations("freecodecamp"))