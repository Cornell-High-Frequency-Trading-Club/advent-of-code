"""
Day 5 Advent of Code

[/3] [1->9] [oct] [*5] [2] [0->9] [3] [bksp] [*9]

"""



def microwave ( command, current_display: int ):
    # division 
    if command[1] == '/': 
        return current_display // int(command[2])

    # mul
    elif command[1] == '*':
        return current_display * int(command[2])

    # bksp
    elif command[1] == 'b':
        return current_display // 10

    # oct
    elif command[1] == 'o':
        return int(oct(current_display)[2:]) 
    
    
    # replace
    elif command[2] == '-':
        str_display = str(current_display)
        sub_string = str_display.replace(command[1], command[4])
        return int(sub_string)

    # typing
    else: 
        return (current_display * 10) + int(command[1])
    

commands = ["[/3]", "[1->9]", "[oct]", "[*5]", "[2]", "[0->9]", "[3]", "[bksp]", "[*9]"]

outcomes = {0}
triples = []

for i in range(len(commands)):
    for j in range(len(commands)):
        for k in range(len(commands)):
            poss = [commands[i], commands[j], commands[k]]
            triples.append(poss)

for item in triples:
    display = 0
    for command in item:
        display = microwave(command, display)
    outcomes.add(display)
    

sum = 0
for thing in outcomes:
    sum += thing

print(sum)