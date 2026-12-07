

f = open("input.txt", "r")
data = f.read()
f.close()

def build_print_square(square):
    list_square = []
    
    for line in square:
        tmp = []
        for char in line:
            tmp.append(char)
            
        list_square.append(tmp)
    
    return list_square

def print_square(count, mu,nu,rho,gamma, square): #tuples of ints (line, index in line)
    # prints the normal grid with the 4 squares we called a square highlighted
    print_square = [row.copy() for row in square]
    
    print_square[mu[0]][mu[1]] = "X"
    print_square[nu[0]][nu[1]] = "X"
    print_square[rho[0]][rho[1]] = "X"
    print_square[gamma[0]][gamma[1]] = "X"
    
    print(f"\n======= square {count} ========")
    print(f"\n{mu}, {nu}, {rho}, {gamma}\n")
    
    for line in print_square:
        print(line)
    
    print(f"======= ;;;;;;;;;; ========\n")





# going to look at strings positions to try to build all squares keep a set of tuples of (square coords x,y) and all just keep pairings of some directoin so ill first pick parings of the x direction so look at lal paris of two in the x direction in any line then look down from all of those points count squres then move and try again shouldnt need set but will use at the start to keep it ordered

# f = open("testinput.txt", "r")
# data = f.read()
# f.close()

lines = data.splitlines()

print(f"{len(lines)}\n")

count = 0

for i, line in enumerate(lines):
    for j, char in enumerate(line):
        if char == "#":
            for k in range(j+1, len(line)):
                if line[k] == "#":
                    #print(f"valid top pair: ({i},{j}) & ({i},{k})")
                    dist = k - j
                    if i+dist < len(lines) and lines[i+dist][k] == "#" and lines[i+dist][j] == "#":
                        #print(f"new valid square: ({dist},{j}) & ({dist},{k})")
                        count += 1
                        #print(f"new valid square line:{i}: {j},{k}")

print(f"part1 squares: {count}")

if lines[0][0] == lines[0][2] == lines[2][0] == lines[2][2] == '#':
    print("green fn!")
                        


# this gives valid rectangles oops its simplier than this!
rect = False
if rect:
    for i, line in enumerate(lines):
        prn = []
        for j, char in enumerate(line):
            #prn.append(char)
            if char == "#":
                for k in range(j+1, len(line)):
                    if line[k] == "#":
                        for p in range(i+1, len(lines)):
                            if lines[p][j] == "#" and lines[p][k] == "#":
                                #print("valid square!")
                                count += 1
                        
                
        #print(prn)
    print(count)
    
    # no it doesnt im retarded fn
    for i, line in enumerate(lines):
        for j, char in enumerate(line): # go through and find first # in line
            if char == "#":
                for p in range(i+1, len(lines)): # next line
                    # since above functino gets normal squares we can just look at rotated squares, so first look at line below next position and so on just need to check mirror positions to see if we have square
                    for k in range(j+1, len(line)): #next position
                        if -1 < i-k+j < len(lines) and -1 < p-k+j < len(lines) and -1 < j-i+p < len(line) and 1 < k-i+p < len(line) and lines[i-k+j][j-i+p] == lines[p-k+j][k-i+p] == "#":
                            rotated.add((i-k+j, p-k+j, j-i+p, k-i+p, i,j,p,k))
                            # check mirror positions
                            count += 1
                            print_square(count, (i-k+j, j-i+p), (p-k+j, k-i+p), (i,j),(p,k),square)

rotated = set()


square = build_print_square(lines)
# for line in square:
#     print(line)
# print_square(1, (0,0),(1,1),(1,0),(0,1),square)


#rotated squares

# this again finds rectangles :((
for i, line in enumerate(lines):
    for j, char in enumerate(line): # go through and find first # in line
        if char == "#":
            for p in range(i+1, len(lines)): # next line
                # since above functino gets normal squares we can just look at rotated squares, so first look at line below next position and so on just need to check mirror positions to see if we have square
                for k in range(j+1, len(line)): #next position
                    if lines[p][k] == '#':
                        if -1 < i-k+j < len(lines) and -1 < p-k+j < len(lines) and -1 < j-i+p < len(line) and -1 < k-i+p < len(line) and lines[i-k+j][j-i+p] == "#" and  lines[p-k+j][k-i+p] == "#":
                            rotated.add((i-k+j, p-k+j, j-i+p, k-i+p, i,j,p,k))
                            # check mirror positions
                            count += 1
                            #print_square(count, (i-k+j, j-i+p), (p-k+j, k-i+p), (i,j),(p,k),square)
                            
                            #print(f"\n{(i-k+j, j-i+p)} , {(p-k+j, k-i+p)} & {lines[p-k+j][k-i+p]}, {(i,j)}, {(p,k)}\n")
                            #print(f"")
                        
                        
                        
print(f"part 2 count: {count}")
print(len(rotated))    

print(lines[3][2])
             


