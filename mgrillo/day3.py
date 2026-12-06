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

# content = [
#     '.#...'
#     '....#'
#     '.....'
#     '#....'
#     '...#.'
#     ]

# content = [
#     '..#....',
#     '....#..',
#     '.#....#',
#     '...#...',
#     '#....#.',
#     '..#....',
#     '....#..'
#     ]

# content = [
#     '#.###',
#     '.##.#',
#     '##.##',
#     '.#.#.',
#     '.##.#'
# ]

# content = [
#     '#######',
#     '#######',
#     '#######',
#     '#######',
#     '#######',
#     '#######',
#     '#######'
# ]

# content = [
#     '#..#..#',
#     '.......',
#     '.......',
#     '#..#..#',
#     '.......',
#     '.......',
#     '#..#..#'
# ]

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

def artificial_patterns_rotate(content):

    num_artificial_patterns = 0

    for i in range(len(content)):
        for j in range(len(content[0])):
            if (content[i][j] == '#'):
                for k in range(1, len(content)*min(len(content)-i, len(content[0])-j)):
                    for l in range(k):
                        if ((i+l < len(content)) and (i+k < len(content))
                            and (j+k-l < len(content[0]) and (j+k-2*l < len(content[0])))):
                            if ((j+k-l >= 0) and (j+k-2*l >= 0) and (j-l >= 0)):
                                if (content[i+l][(j+k-l)] == '#' and
                                    content[(i+k-l)][j-l] == '#' and
                                    content[(i+k)][(j+k-2*l)] == '#'):
                                    num_artificial_patterns += 1
                                    print(i, j, k, l)
                                    print("+1")

    return num_artificial_patterns

print(artificial_patterns_rotate(content))