#import numpy as np
from collections import Counter

input = "bbvrgrbgogrbvrbgbrrbgogbvgbvrgvgbvrgovboggrovvvgvrgvrvogrrrbvgrbrggbbvbrgbgvvrrogvvobvgggrbogvvvbororobvgggbgbgrogvrgvvggbbvvbrggbgvgvggbovgbrrvrgrgggrgbrgbgbgobvbvvbbbbgbvgvrrrgrgrgrbggobbgbgvbvgrbgbrbvrovvvvbroobgvbbogovgroogbvgrvrgggvrroobgvbbgvorgvgogbobgobvvgoggrbrgbrgbgbbgogbvgrobbbvgvvgvrgbrbgbgvggrrbrovgggbrbvrgborrggvbbvbgbvrgvbvrbgggbrovgbobbvgrvbboggrrrbbrborovogvrrbororgvbrbobgovbbbvrbogvbogvgvbrorbbrbbggrogggbrgobbrggoogrogvrbvvrgvgvgggbvovobrvggvggbrbggrvboorbborbbggbrgggvgvgbogbbrogvbrggvrogrvvgvgbbvovgrgbgbgvvgvrvrbbrggbgvbbvbbbrbvborrbvvrgbrorbvvrvggboogbrvorbbovbgrrggbrvogvgvggbvbvgorggggrvrvvogbvorgvgbgggvggrgovbvgrvboovgovbbgorgovgbgoboggrvvvbgbvvvvvbbogvrbrvogrbrgvggrrrgbvgbbgrgbbggbrbgvrbgorbvbvgvgbbobrbbbobgvvvogvvvrbrgvvbgbbgogrgrgggvrrogbrbrrrbrrgbvrvbvrvovbvgbbbbgggggvbgbvgrgbbvbvgrgvrovvgvrggvvgvboborbrbobgbrbggbvrvgogbbgggvbvbvbbbrggbggvbrvbgrrbvgvgbgoogbgrrgrgrvrrvgrbbbggvvbbobobvvoobrrvvvvbrbbogrvoobogbgorvbgrbgbvbgvvvobrbbgvgborrobrrgbbrogvorggborbrgvogvrobv"

# repeat in: r -> o -> y -> g -> b -> v (6 colors)

colors = "roygbv"
indicies = {} # letter -> index

for i, color in enumerate(colors):
    indicies[color] = i

print(indicies)
print("\n")

matrix = []

for i in range(6):
    line = []
    for j in range(6):
        if i == j:
            line.append(6)
        elif j < i:
            line.append(6-i+j)
        else:
            line.append(j-i)
       
    #print(line)
    matrix.append(line)

for line in matrix:
    print(line)
    
print("\n")
        
distance = 0

for i in range(len(input)):
    if i == 0:
        distance += matrix[0][indicies[input[i]]]
        #print(f"moving from {input[0]} to {input[i]} distance: {matrix[indicies[input[i-1]]][indicies[input[i]]]}")
    else:
        distance += matrix[indicies[input[i-1]]][indicies[input[i]]]
        #print(f"moving from {input[i-1]} to {input[i]} distance: {matrix[indicies[input[i-1]]][indicies[input[i]]]}")
    
print(f"answer 1: {distance}\n\n")


# robot starting at red still need to get all reds then all blues then so on

counts = Counter(input)

current_col = 'r'
max_dist = 0

#make sure red exists
# counts['r'] = 0

if counts['r'] > 0:
    max_dist += 6 # can go from red to red at start
    counts['r'] -= 1
    max_dist += 6*counts['r']
    
else:
    for i in range(len(colors)):
        if counts[colors[-1-i]] > 0: #check for first non zero color fartherset so backwards
            max_dist += matrix[0][indicies[colors[-1-i]]]
            counts[colors[-1-i]] -= 1
            current_col = colors[-1-i]
            continue

#after first red one could clean up

for i in range(len(colors) - 1):
        if counts[colors[-1-i]] > 0: #check for first non zero color fartherset so backwards
            
            max_dist += matrix[indicies[current_col]][indicies[colors[-1-i]]]
            counts[colors[-1-i]] -= 1
            
            max_dist += counts[colors[-1-i]] * 6
            current_col = colors[-1-i]
            continue
        
# for color in colors:
#     print(f"{color}: {counts[color]}")
    
print(f"answer 2: {max_dist}")

 

        


