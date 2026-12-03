PATH = "Day 3/input.txt"

input = open(PATH, 'r')

grid = input.readlines()
points = []
TREE = '#'
trees = []
i = 0
squares = 0

for x in range(len(grid)):
    trees.append([])
    for y in range(len(grid[x])):
        if grid[x][y] is TREE:
            trees[i].append((x,y))
    i += 1
    

for x in range(len(grid)):
    for y in range(len(grid[x])):
        if grid[x][y] is TREE:
            j = max(x,y) # The dimension thats closest to the far edge
            for i in range(1,max(len(grid)-j,0)):
                if grid[x+i][y] is TREE and grid[x][y+i] is TREE and grid[x+i][y+i] is TREE :
                    squares += 1
   
print("The number of squares is " + str(squares))