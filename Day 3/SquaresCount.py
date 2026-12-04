PATH = "Day 3/input.txt"

input = open(PATH, 'r')

grid = input.readlines()
points = []
TREE = '#'
trees = []
i = 0
squares = 0
rotatedSquares = 0
width = len(grid[0].replace('\n',''))
length = len(grid)

for x in range(width):
    for y in range(length):
        if grid[x][y] is TREE:                    
            distToFarEdge = max((width - x) + (length - y) - 1 , 0)   # >= max side length  
            for sideLength in range(1, distToFarEdge):
                #sideLength = len(grid) - (x+size)
                for i in range(1,sideLength+1):
                    j = sideLength - i
                    if 0 <= x-j and x+i < width and y+i+j < length: # Coarse Pruning
                        if grid[x+i][y+j] is TREE and grid[x-j][y+i] is TREE and grid[x+i-j][y+j+i] is TREE  :
                            rotatedSquares += 1
                            if (j == 0):
                                squares += 1
   
print("The number of squares is " + str(squares))
print("The total number of squares including rotations is " + str(rotatedSquares))