"""
Day 1 Advent of Coding
"""
from collections import Counter

# Open file and split by '\n' 
with open("input1.txt") as input:
    nums = input.read().splitlines()

# Convert to ints
for i in range(len(nums)):
    nums[i] = int(nums[i])

# Place in dict by frequency
freq_dict = dict(Counter(nums))

key_3 = sorted(freq_dict.items(), key=lambda item: item[1], reverse=True)[:3]

val = 1
for key in key_3:
    val *= key[0]

print(val)