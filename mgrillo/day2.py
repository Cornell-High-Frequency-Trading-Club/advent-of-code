f = open('inputday2.txt', 'r')
content = f.read()

def robot_distance(content):
    #roygbv can be represented by incrementing the distance traveled pointer % 6
    roygbv_dict = {}
    roygbv_dict['r'] = 0
    roygbv_dict['o'] = 1
    roygbv_dict['y'] = 2
    roygbv_dict['g'] = 3
    roygbv_dict['b'] = 4
    roygbv_dict['v'] = 5

    distance_traveled = 0

    for i in range(len(content)):
        if (distance_traveled % 6 == roygbv_dict[content[i]]):
            distance_traveled += 6
        else:
            while(distance_traveled % 6 != roygbv_dict[content[i]]):
                distance_traveled += 1

    return distance_traveled


def robot_distance_rearranged(content):
    roygbv_dict = {}
    roygbv_dict['r'] = 0
    roygbv_dict['o'] = 5
    roygbv_dict['y'] = 4
    roygbv_dict['g'] = 3
    roygbv_dict['b'] = 2
    roygbv_dict['v'] = 1

    distance_traveled = 0

    # Check which waypoint traveling occured
    occured = []
    for i in range(len(content)):
        if content[i] not in occured:
            occured.append(content[i])
    print(occured)

    # Sort the waypoint list in order that provies largest distance to travel
    occured_sorted = []
    for i in range(len(occured)):
        min_value = 6
        min_occured = occured[0]
        for j in range(len(occured)):
            if roygbv_dict[occured[j]] < min_value:
                min_value = roygbv_dict[occured[j]]
                min_occured = occured[j]

        occured.remove(min_occured)
        occured_sorted.append(min_occured)

    print(occured_sorted)
                    
    robot_distance_rearranged = robot_distance(occured_sorted)

    print(robot_distance_rearranged)

    distance_traveled = (((len(content) - len(occured_sorted)) * 6)
                         + robot_distance_rearranged)

    return distance_traveled


print(robot_distance(content))

print(robot_distance_rearranged(content))

