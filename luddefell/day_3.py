from collections import defaultdict

with open("input_day3.txt") as f:
    raw_data = f.read().splitlines()

# what if we could preprocess the data in a way and get the count across each
    # HOW DO WE DO THIS


def solve(data):
    # line pairs is dict of offsets to leftmost vertex
    line_pairs = defaultdict(list)
    # a square is defined by having each of its vertices
    # being the same distance away from each other
    squares = 0
    for line_index, line in enumerate(data):
        trees = []
        for entry_index, entry in enumerate(line):
            if entry == "#":
                if len(trees) == 0:
                    trees.append((line_index, entry_index))
                else:
                    # loop through all prior trees on this line and add them to pair memroy````
                    for tree in trees:
                        # offset = tree - entry - 1
                        line_pairs[entry_index - tree[1] - 1].append(tree)
                    trees.append((line_index, entry_index))
        # offset = (entry_index - tree[1]) + (line_index - tree[0]) -1

    # part 2 additions above
    for offset in line_pairs:
        # line pair is a list of trees where a tree is a leftmost vertex of line_index and entry_index
        memory = defaultdict(tuple)
        line_pair = line_pairs[offset]
        # print(offset)
        # print(line_pair)
        # want to loop through and check for squres here for each pair there is better way to do this
        for leftmost_vertex in line_pair:
            for tree in line_pair:
                if (
                    leftmost_vertex[1] == tree[1]
                    and (memory[tree] != leftmost_vertex)
                    and ((leftmost_vertex[0] - tree[0] - 1) == offset)
                ):
                    print(leftmost_vertex, tree)
                    memory[leftmost_vertex] = tree
                    squares += 1
    return squares
    # need to check that it hasnt already been accounted for
    # need that entries are in line


def main():
    print(solve(raw_data))


if __name__ == "__main__":
    main()
