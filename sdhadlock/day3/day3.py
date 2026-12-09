"""
Day 3 Advent of Coding
"""
from collections import Counter

# Open file and split by '\n' 
with open("input3.txt") as input:
    forests = input.read().splitlines()

poo = []

for forest in forests:
    temp = []
    for i in range(len(forest)):
        if forest[i] == '#':
            temp.append(i)
    poo.append(temp)
        
# for pee in poo:

for i in range(forests):
    for k in range(i+1,forests):
        # something
        break