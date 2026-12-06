f = open('inputday5.txt', 'r')
buttons = f.read().split()

buttons = ['[9]', '[*9]', '[/2]', '[1->9]', '[oct]', '[bksp]']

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
        print(incoming_number, num_out)
        return incoming_number


# print(button_operation('[*9]', 1))
# print(button_operation('[/9]', 10))
# print(button_operation('[bksp]', 8532))
# print(button_operation('[4]', 1))


# print(button_operation('[oct]', 80))
#print(button_operation('[1->2]', 111))

# number_0 = 0
# number_0 = button_operation("[9]", number_0)
# number_0 = button_operation("[9]", number_0)
# number_0 = button_operation("[9]", number_0)
# print(number_0)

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
    print('next4')
    # four buttons pressed
    for button_1 in buttons:
        for button_2 in buttons:
            for button_3 in buttons:
                for button_4 in buttons:
                    num_obtained = 0
                    num_obtained = button_operation_capped(button_1, num_obtained)
                    num_obtained = button_operation_capped(button_2, num_obtained)
                    num_obtained = button_operation_capped(button_3, num_obtained)
                    num_obtained = button_operation_capped(button_4, num_obtained)
                    obtainable_numbers.add(num_obtained)
    print('next5')
    # five buttons pressed
    for button_1 in buttons:
        for button_2 in buttons:
            for button_3 in buttons:
                for button_4 in buttons:
                    for button_5 in buttons:
                        num_obtained = 0
                        num_obtained = button_operation_capped(button_1, num_obtained)
                        num_obtained = button_operation_capped(button_2, num_obtained)
                        num_obtained = button_operation_capped(button_3, num_obtained)
                        num_obtained = button_operation_capped(button_4, num_obtained)
                        num_obtained = button_operation_capped(button_5, num_obtained)
                        obtainable_numbers.add(num_obtained)
    print('next6')
    # six buttons pressed
    for button_1 in buttons:
        for button_2 in buttons:
            for button_3 in buttons:
                for button_4 in buttons:
                    for button_5 in buttons:
                        for button_6 in buttons:
                            num_obtained = 0
                            num_obtained = button_operation_capped(button_1, num_obtained)
                            num_obtained = button_operation_capped(button_2, num_obtained)
                            num_obtained = button_operation_capped(button_3, num_obtained)
                            num_obtained = button_operation_capped(button_4, num_obtained)
                            num_obtained = button_operation_capped(button_5, num_obtained)
                            num_obtained = button_operation_capped(button_6, num_obtained)
                            obtainable_numbers.add(num_obtained)
    # print('next7')
    # # seven buttons pressed
    # for button_1 in buttons:
    #     for button_2 in buttons:
    #         for button_3 in buttons:
    #             for button_4 in buttons:
    #                 for button_5 in buttons:
    #                     for button_6 in buttons:
    #                         for button_7 in buttons:
    #                             num_obtained = 0
    #                             num_obtained = button_operation_capped(button_1, num_obtained)
    #                             num_obtained = button_operation_capped(button_2, num_obtained)
    #                             num_obtained = button_operation_capped(button_3, num_obtained)
    #                             num_obtained = button_operation_capped(button_4, num_obtained)
    #                             num_obtained = button_operation_capped(button_5, num_obtained)
    #                             num_obtained = button_operation_capped(button_6, num_obtained)
    #                             num_obtained = button_operation_capped(button_7, num_obtained)
    #                             obtainable_numbers.add(num_obtained)
    # print('next8')
    # # eight buttons pressed
    # for button_1 in buttons:
    #     for button_2 in buttons:
    #         for button_3 in buttons:
    #             for button_4 in buttons:
    #                 for button_5 in buttons:
    #                     for button_6 in buttons:
    #                         for button_7 in buttons:
    #                             for button_8 in buttons:
    #                                 num_obtained = 0
    #                                 num_obtained = button_operation_capped(button_1, num_obtained)
    #                                 num_obtained = button_operation_capped(button_2, num_obtained)
    #                                 num_obtained = button_operation_capped(button_3, num_obtained)
    #                                 num_obtained = button_operation_capped(button_4, num_obtained)
    #                                 num_obtained = button_operation_capped(button_5, num_obtained)
    #                                 num_obtained = button_operation_capped(button_6, num_obtained)
    #                                 num_obtained = button_operation_capped(button_7, num_obtained)
    #                                 num_obtained = button_operation_capped(button_8, num_obtained)
    #                                 obtainable_numbers.add(num_obtained)
    # print("next")
    # # nine buttons pressed
    # for button_1 in buttons:
    #     for button_2 in buttons:
    #         for button_3 in buttons:
    #             for button_4 in buttons:
    #                 for button_5 in buttons:
    #                     for button_6 in buttons:
    #                         for button_7 in buttons:
    #                             for button_8 in buttons:
    #                                 for button_9 in buttons:
    #                                     num_obtained = 0
    #                                     num_obtained = button_operation_capped(button_1, num_obtained)
    #                                     num_obtained = button_operation_capped(button_2, num_obtained)
    #                                     num_obtained = button_operation_capped(button_3, num_obtained)
    #                                     num_obtained = button_operation_capped(button_4, num_obtained)
    #                                     num_obtained = button_operation_capped(button_5, num_obtained)
    #                                     num_obtained = button_operation_capped(button_6, num_obtained)
    #                                     num_obtained = button_operation_capped(button_7, num_obtained)
    #                                     num_obtained = button_operation_capped(button_8, num_obtained)
    #                                     num_obtained = button_operation_capped(button_9, num_obtained)
    #                                     obtainable_numbers.add(num_obtained)

    sum = 0
    for ob_num in obtainable_numbers:
        sum += ob_num
    return sum

print(fancy_microwave(buttons))