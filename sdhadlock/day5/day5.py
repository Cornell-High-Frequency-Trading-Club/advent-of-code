"""
Day 5 Advent of Code

[/3] [1->9] [oct] [*5] [2] [0->9] [3] [bksp] [*9]

"""



def microwave ( command, current_display ):
    # division 
    if command[1] == '/': 
        current_display //= int(command[2])

    # mul
    elif command[1] == '*':
        current_display *= int(command[2])

    # bksp
    elif command[1] == 'b':
        current_display //= 10

    # oct
    elif command[1] == 'o':
        temp = oct(current_display)
        current_display = int(temp[2:])

    # replace
    elif command[2] == '-':
        pass
        # for char in str(current_display):
        #     for i in range(len(current_display)):
        #         if current_display[i] == command[1]:
        #             current_display[i] = int(command[4])

    # typing
    else: 
        current_display * 10
        current_display += int(command[1])
    

display = 0

commands = ["[3]", "[1->9]", "[oct]", "[*5]", "[2]", "[0->9]", "[3]", "[bksp]", "[*9]"]

for command in commands:
    microwave(command, display)
    print(display)