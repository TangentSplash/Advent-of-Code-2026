PATH = "Day 2/input.txt"

input = open(PATH, 'r')

lines = input.readline()
lines = lines.strip("\n")
#rogybv
path = {
    "r" : 0,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5
    }

length = len(path)

position = 0
totalDist = 0

for instr in lines:
    stepDist = (path[instr] - position) % length
    if(stepDist == 0):
        stepDist = length
    totalDist += stepDist
    # Current Position changes by stepDist 
    position += stepDist
    position %= length 
    
    
print("The robot travels " + str(totalDist))

#2331 too low