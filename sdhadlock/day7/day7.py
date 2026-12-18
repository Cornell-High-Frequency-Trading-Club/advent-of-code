"""
Advent of Code Day 7!
"""

with open("input7.txt") as input:
    instructions = input.read().splitlines()

class Exact:
    def __init__(self, name, loc):
        self.name = name
        self.loc  = loc

class Relative:
    def __init__(self, name, dist, start):
        self.name = name
        self.dist = dist
        self.start = start

class Between:
    def __init__(self, name, left, right):
        self.name = name
        self.left = left
        self.right = right

points = {}

def decode(instruction : str):
    start = instruction.find(" ")
    
    if( instruction[start:(start+5)] == " is a"):

        comma = instruction.find(",")
        x = int(instruction[(start+7):comma])
        y = int(instruction[(comma+1):])
        name = instruction[:start]
        new_point = Exact(name, (x,y))
        points[name] = new_point

    elif( instruction[start:(start+5)] == " is b"):
        
        name = instruction[:start]
        guys = instruction[(start+12):]
        guys_space = guys.find(" ")
        left  = guys[:guys_space]
        right = guys[(guys_space+5):]
        new_point = Between(name, left, right)
        points[name] = new_point

    else:

        name = instruction[:start]
        comma = instruction.find(",")
        y_sub = instruction[(comma+1):]
        y_space = y_sub.find(" ")
        x = int(instruction[(start+4):comma])
        y = int(y_sub[:y_space])
        a = y_sub[(y_space+6):]
        new_point = Relative(name, (x,y), a)
        points[name] = new_point

# Make the proper list
for instruction in instructions:
    decode(instruction)

def betweener( a, b ):
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)

def relativer( loc, a):
    return (a[0] + loc[0], a[1] + loc[1])


def find( input : str):
    input = points[input]

    if isinstance(input, Between):

        left = find(input.left)
        right = find(input.right)
        return betweener(left, right)
    
    elif isinstance(input, Relative):
        start = find(input.start)
        dist  = input.dist
     
        return relativer(dist, start)
    
    elif isinstance(input, Exact):
        loc = input.loc
        return loc
    
print(find("SHOVEL"))
