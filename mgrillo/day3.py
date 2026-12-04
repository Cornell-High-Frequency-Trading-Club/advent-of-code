f = open('inputday3.txt', 'r')
content = f.read().split()

# content = [
#     '#####',
#     '#####',
#     '#####',
#     '#####',
#     '#####'
#     ]


# content = [
#     '......',
#     '#.....',
#     '......',
#     '...#..',
#     '......'
#     ]

def artificial_patterns(content):

    num_artificial_patterns = 0

    for i in range(len(content)):
        for j in range(len(content[0])):
            if (content[i][j] == '#'):
                for k in range(1, min(len(content)-i, len(content[0])-j)):
                    if (content[i+k][j] == '#' and content[i][j+k] == '#'
                        and content[i+k][j+k] == '#'):
                        num_artificial_patterns += 1

    return num_artificial_patterns

print(artificial_patterns(content))