with open("input_day11.txt") as f:
    raw_data = f.read().splitlines()


def solve(data):
    acc = 2026
    # if statements
    for line in data:
        operands = line.split(" ")
        print(operands)
        if "+" in operands:
            if "<" in operands:
                if acc < int(operands[-1]):
                    acc += int(operands[4])
            elif ">" in operands:
                if acc > int(operands[-1]):
                    acc += int(operands[4])
            else: 
                acc += int(operands[-1])
        if "-" in operands:
            if "<" in operands:
                if acc < int(operands[-1]):
                    acc = int(operands[2]) - acc
            elif ">" in operands:
                 if acc > int(operands[-1]):
                    acc = int(operands[2]) - acc
            else: 
                acc = int(operands[-3]) - acc
        print(acc)
    return acc
            
def backwards(val):
    

def main():
    print(solve(raw_data))


if __name__ == "__main__":
    main()
