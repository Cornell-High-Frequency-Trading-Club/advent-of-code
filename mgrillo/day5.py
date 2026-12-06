f = open('inputday5.txt', 'r')
buttons = f.read().split()

#buttons = ['[9]', '[*9]', '[/2]', '[1->9]', '[oct]', '[bksp]']

# Definition for button operation on fancy microwave
def button_operation(button, incoming_number):
    num_out = incoming_number

    if button == "[oct]":
        oct_str = str(oct(incoming_number))
        num_out = int(oct_str[2:])

    elif button == "[bksp]":
        num_out = int(incoming_number / 10)

    elif button[:2] == "[/":
        num_out = int(incoming_number / int(button[2:-1]))

    elif button[:2] == "[*":
        num_out = incoming_number * int(button[2:-1])

    elif button[2:4] == "->":
        num_list_out = list(str(incoming_number))
        for i in range(len(num_list_out)):
            if num_list_out[i] == button[1]:
                num_list_out[i] = button[4]
        num_out = int("".join(num_list_out))

    else:
        num_out = incoming_number * 10 + int(button[-2])

    return num_out

# Definition for button operation on fancier microwave
def button_operation_capped(button, incoming_number):
    num_out = incoming_number

    if button == "[oct]":
        oct_str = str(oct(incoming_number))
        num_out = int(oct_str[2:])

    elif button == "[bksp]":
        num_out = int(incoming_number / 10)

    elif button[:2] == "[/":
        num_out = int(incoming_number / int(button[2:-1]))

    elif button[:2] == "[*":
        num_out = incoming_number * int(button[2:-1])

    elif button[2:4] == "->":
        num_list_out = list(str(incoming_number))
        for i in range(len(num_list_out)):
            if num_list_out[i] == button[1]:
                num_list_out[i] = button[4]
        num_out = int("".join(num_list_out))

    else:
        num_out = incoming_number * 10 + int(button[-2])

    if (num_out < 10000):
        return num_out
    else:
        return incoming_number

# Counting button presses on fancy microwave
def fancy_microwave(buttons):

    obtainable_numbers = set()

    # one button press
    for button in buttons:
        num_obtained = 0
        num_obtained = button_operation_capped(button, num_obtained)
        obtainable_numbers.add(num_obtained)

    # two buttons pressed
    for button_1 in buttons:
        for button_2 in buttons:
            num_obtained = 0
            num_obtained = button_operation_capped(button_1, num_obtained)
            num_obtained = button_operation_capped(button_2, num_obtained)
            obtainable_numbers.add(num_obtained)


    # three buttons pressed
    for button_1 in buttons:
        for button_2 in buttons:
            for button_3 in buttons:
                num_obtained = 0
                num_obtained = button_operation_capped(button_1, num_obtained)
                num_obtained = button_operation_capped(button_2, num_obtained)
                num_obtained = button_operation_capped(button_3, num_obtained)
                obtainable_numbers.add(num_obtained)
    
    sum = 0
    for ob_num in obtainable_numbers:
        sum += ob_num
    return sum

# Algorithm to count on the unlimited microwave
def fancy_microwave_unlimited(buttons):

    prev_obtainable_numbers = set()
    obtainable_numbers = set()
    new_obtainable_numbers = set()
    obtainable_numbers.add(0)
    new_obtainable_numbers.add(0)

    # when the obtainable_numbers set stops changing, then it has concluded
    while(obtainable_numbers != prev_obtainable_numbers):
        for ob_num in obtainable_numbers:
            for button in buttons:
                num_obtained = ob_num
                num_obtained = button_operation_capped(button, num_obtained)
                new_obtainable_numbers.add(num_obtained)
        prev_obtainable_numbers = obtainable_numbers.copy()
        obtainable_numbers = new_obtainable_numbers.copy()

    sum = 0
    for ob_num in obtainable_numbers:
        sum += ob_num
    return sum

print(fancy_microwave_unlimited(buttons))