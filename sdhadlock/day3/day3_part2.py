"""
Day 3 Advent of Coding, Part 2
"""

# Open file and split by '\n' 
with open("input3.txt") as input:
    forests = input.read().splitlines()

poo = {}
pee = set()

count = 0

# Make set of all trees location:
for i in range(len(forests)):
    temp = []
    for j in range(len(forests[i])):
        if forests[i][j] == '#':
            temp.append(j)
    poo[i] = temp

# Set of all tree (x,y) to lookup
for key in poo:
    for item in poo[key]:
        pee.add((key,item))

for i in range(len(poo)):
    for j in poo[i]: 

        for k in range(i, len(forests)):            
            for l in range(j + 1, len(forests[0])): 
                height = k - i
                width = l - j

                if (k, l) in pee and (k - width, l + height) in pee and (i - width, j + height) in pee:
                    count += 1

print(count)