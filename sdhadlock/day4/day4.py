"""
Advent of Code Day 4!
"""

with open("input4.txt") as input:
    barcodes = input.read().splitlines()

instructions = 0 

poo = []
for code in barcodes:
    pee = [code]
    # pee = []
    total = len(code)
    variety = 0 
    q_count = 0
    tracker = { 'r': False, 'o': False, 'y': False, 'g': False, 'b': False, 'v': False }
    for char in code:
        if char == '?':
            q_count += 1
        else:
            if not tracker[char]:
                variety += 1
                tracker[char] = True
    nq_count = len(code) - q_count
    
    pee.append(total)     # 1
    pee.append(q_count)   # 2...
    pee.append(variety) 
    pee.append(nq_count)         
    poo.append(pee)


print(poo[10:17])

for turd in poo: 
    if turd[3] == 0 or turd[3] == 1:
        instructions += 1


print(instructions)