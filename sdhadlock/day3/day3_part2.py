"""
Day 3 Advent of Coding, Part 2
"""

# Open file and split by '\n' 
with open("input3.txt") as input:
    forests = input.read().splitlines()

dim = 141

poo = []
count = 0

# Make set of all trees location
# for forest in forests:
#     temp = []
#     for i in range(len(forest)):
#         if forest[i] == '#':
#             temp.append(i)
#     poo.append(set(temp))   



# for i in range(len(poo)):
#     for k in range(i + 1, len(poo)):
#         d = k - i
#         for n in poo[i]:
#             if n in poo[k] and n + d in poo[i] and n + d in poo[k]:
#                 count += 1

# print(count)

"""
distance of vertices is always same duh its a square .

#...#
.....
.....
.....
#...#

.#...
....#
.....
#....
...#.

...#.
#....
.....
....#
.#...

"""