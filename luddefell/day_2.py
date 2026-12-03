import sys
from collections import defaultdict


with open("input_day2.txt") as f:
    raw_data = f.read().strip()

distance_maps_orgins = {"r": {"r" : 6, "v" : 5, "b": 4, "g" : 3, "y" : 2, "o" : 1},
                            "o" : {"o" : 6, "r" : 5, "v": 4, "b" : 3, "g" : 2, "y" : 1},
                            "y" : {"y": 6, "o" : 5, "r" : 4, "v" : 3, "b" : 2, "g" : 1},
                            "g" : {"g": 6, "y": 5, "o": 4, "r": 3, "v" : 2, "b" : 1},
                            "b" : {"b": 6, "g": 5, "y": 4, "o" : 3, "r" : 2, "v": 1},
                            "v": {"v": 6, "b": 5, "g": 4, "y" : 3, "o" : 2, "r": 1}}
# pattern: roygbv roygbvroygbvroygbvroygbvroygbvroygbvroygbv



def rearange(data):
    past = "r"
    ## have to check the first R <-- probably doesnt matter
    cache = defaultdict(int)
    ## create a hist
    for entry in data:
        cache[entry] += 1
    ## reconstruct
    past = "r"
    result = ""
    for i in range(len(data)):
        i_dict = distance_maps_orgins[past].keys()
        for key in i_dict:
            if cache[key] > 0:
                result += key
                cache[key] -= 1
                past = key
                break ## need to stop using breaks
    return result
    
    
def move(data):
    distance = 0
    past = "r"
    for entry in data:
        # need to check for first time. <-- the answer to this was NO
        distance += distance_maps_orgins[past][entry]
        past = entry
    return distance

def main():
    print(rearange(raw_data))
    print(move(rearange(raw_data)))
    
if __name__ == '__main__':
    sys.exit(main())
