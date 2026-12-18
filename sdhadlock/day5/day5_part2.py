"""
Day 5 Advent of Code: Part 2!

[/3] [1->9] [oct] [*5] [2] [0->9] [3] [bksp] [*9]

"""

def microwave ( command, current_display: int ):

    outgoing = current_display
    
    # division 
    if command[1] == '/': 
        outgoing = current_display // int(command[2]) 

    # mul
    elif command[1] == '*':
        outgoing = current_display * int(command[2])

    # bksp
    elif command[1] == 'b':
        outgoing = current_display // 10

    # oct
    elif command[1] == 'o':
        outgoing = int(oct(current_display)[2:]) 
    
    # replace
    elif command[2] == '-':
        str_display = str(current_display)
        sub_string = str_display.replace(command[1], command[4])
        outgoing = int(sub_string)

    # typing
    else: 
        outgoing = (current_display * 10) + int(command[1])

    if ( outgoing < 10000):
        return outgoing

    else: 
        return current_display
    

commands = ["[/3]", "[1->9]", "[oct]", "[*5]", "[2]", "[0->9]", "[3]", "[bksp]", "[*9]"]

outcomes = {0}

import sys
sys.setrecursionlimit(20000)

def the_presser(incoming):
    for command in commands:
        display = microwave(command, incoming)
        if display in outcomes:    
            continue
        outcomes.add(display)        
        the_presser(display)

the_presser(0)
print(sum(outcomes))
        