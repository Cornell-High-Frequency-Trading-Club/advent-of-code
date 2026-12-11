with open("input_day10.txt") as f:
    raw_data = f.read().splitlines()
    pre_processed_data = []
    new_entry = True
    for line in raw_data:
        if new_entry:
            pre_processed_data.append([line])
            new_entry = False
        elif line == '':
            new_entry = True
        else:
            pre_processed_data[-1].append(line)
        

def search()

def solve(data):
    for line, line_index in enumerate(data):
        for col, col_index in enumerate(line):
            if col == '@':





def main():
    print(solve(pre_processed_data))


if __name__ == "__main__":
    main()
