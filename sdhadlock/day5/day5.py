"""
Day 5 Advent of Code

[/3] [1->9] [oct] [*5] [2] [0->9] [3] [bksp] [*9]

"""



def microwave ( command, current_display ):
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
        for i in range(len(str_display)):
            if str_display[i] == command[1]:
                str_display[i] = command[4]
        return int(str_display)

    # typing
    else: 
        return (current_display * 10) + int(command[1])
    

display = 0

commands = ["[3]", "[1->9]", "[oct]", "[*5]", "[2]", "[0->9]", "[3]", "[bksp]", "[*9]"]

for command in commands:
    display = microwave(command, display)
    print(display)