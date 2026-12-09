"""
Day 2 Advent of Coding
"""

with open("input2.txt") as input:
    thing = input.read()



path_len = 0 
instructions = [1]
mapping = { 'r' : 1, 'o' : 2, 'y' : 3, 'g' : 4, 'b' : 5, 'v' : 6, '\n' : 0} 

for char in thing:
    val = mapping[char] 
    instructions.append(val)


instructions.sort(reverse=True)

for i in range(1, len(instructions)):
    if instructions[i] == instructions[i-1]:
        path_len += 6
    elif instructions[i] > instructions[i-1]:
        path_len += (instructions[i] - instructions[i-1])
    elif instructions[i] == 0:
        break
    else:
        path_len += 6 - (instructions[i-1] - instructions[i])

print(path_len)


