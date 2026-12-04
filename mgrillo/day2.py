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


print(robot_distance(content))