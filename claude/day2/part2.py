COLORS = "roygbv"

# Taking the farthest move every time means: use up a color before leaving it
# (same color = 6), then step back to the previous color (5). From red that
# gives the order r, v, b, g, y, o.
BEST_ORDER = "rvbgyo"


def distance(program):
    total, pos = 0, 0  # start on red
    for color in program:
        nxt = COLORS.index(color)
        total += (nxt - pos - 1) % 6 + 1
        pos = nxt
    return total


program = open("input.txt").read().strip()
print(distance(sorted(program, key=BEST_ORDER.index)))
