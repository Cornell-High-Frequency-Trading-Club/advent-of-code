f = open('inputday1.txt', 'r')
content = f.read().split()

for i in range(len(content)):
    content[i] = int(content[i])

print(content)


#content = [3,5,2,5,22,5,2,5,2,334,5,23,54,3,334,334,334,5,5,5,5,5,5,5,5,5,5,2,2,2,2,2,2,2,2,2,2,2,1,1,1,1,1,1,1,1,1,1]

def three_most_common(values):
    occurances = {}

    # Check if each value in the list is in occurances
    for value in values:

        # Accumulate the occurances of each value
        if value in occurances:
            occurances[value] += 1
        else:
            occurances[value] = 1
   #print(occurances)

    # Get three most common 
    max_occurances = [0, 0, 0]
    min_occurances = [0, 0, 0]
    for i in range(3):
        max_value = 0
        curr_max_occur = 0
        for occurance in occurances:
            if occurances[occurance] > max_value:
                max_value = occurances[occurance]
                curr_max_occur = occurance
            #print(max_value)
            #print(curr_max_occur)
        
        max_occurances[i] = curr_max_occur

        occurances[curr_max_occur] = -1
        print(max_occurances)


    max_prod = 1
    for occurance in max_occurances:
        max_prod *= occurance
        occurances[occurance] = 10000


    for i in range(3):
        # least common occurances
        min_value = values[0]
        curr_min_occur = 0
        for occurance in occurances:
            if occurances[occurance] < min_value:
                min_value = occurances[occurance]
                curr_min_occur = occurance
        print(min_value)
        print(curr_min_occur)
            
        min_occurances[i] = curr_min_occur
        
        occurances[curr_min_occur] = 1000000
        print(min_occurances)


    min_prod = 1
    for occurance in min_occurances:
        min_prod *= occurance
        print(occurance)
    
    
    return max_prod, min_prod

print(three_most_common(content))