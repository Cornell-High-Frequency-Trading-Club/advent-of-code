COLORS = "roygbv"


def distance(program):
    total, pos = 0, 0  # start on red
    for color in program:
        nxt = COLORS.index(color)
        total += (nxt - pos - 1) % 6 + 1  # steps forward to the next waypoint of that color
        pos = nxt
    return total


print(distance(open("input.txt").read().strip()))
