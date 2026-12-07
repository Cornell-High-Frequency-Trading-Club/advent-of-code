with open("test.txt") as f:
    raw_data = f.read().splitlines()


def solve(data):
    for line in data:
        current_pat = ""
        for color_index, color in enumerate(line):
            if color != "?":
                print(color_index)
                if len(current_pat) == 0 or len(current_pat) % color_index > len(current_pat)-1:
                    current_pat += color
                elif (current_pat+color)[len(current_pat) % color_index] != color:
                    # complicated adding logic needed
                    i = 0
                    while (current_pat+color)[len(current_pat) % color_index] != color:
                        current_pat += current_pat[len(current_pat)%i]
                        i+=1
                    print(i)
                    current_pat+= color
    return current_pat


def main():
    print(solve(raw_data))


if __name__ == "__main__":
    main()
