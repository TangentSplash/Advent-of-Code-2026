from operator import itemgetter


PATH = "Day 2/input.txt"

input = open(PATH, 'r')

line = input.readline()
line = line.strip("\n")
#rogybv

PATH = ["r","o","y","g","b","v"]

length = len(PATH)

position = 0 # Start at red
totalDist = 0

for instr in line:
    stepDist = (PATH.index(instr) - position) % length
    if(stepDist == 0):
        stepDist = length
    totalDist += stepDist
    # Current Position changes by stepDist 
    position += stepDist
    position %= length 
    
    
print("The robot travels " + str(totalDist))

dist2 = 0
distBetweenDiff = length
INITIAL = 'r'
instr = INITIAL
prev = ""
diffDist = 0

for i in range(length):
    num = line.count(instr)
    if (num > 0 and i != 0 ):
        num -= 1
    sameInstrDist = (num) * length 
    dist2 += sameInstrDist + diffDist
    line = line.replace(instr,"")
    
    if (i < length - 1):
        prev = instr
        while True: # Get the next furthest instruction
            instr = PATH[(PATH.index(instr) - 1) % 6]
            diffDist = (PATH.index(instr) - PATH.index(prev)) % 6
            if (instr == INITIAL):
                i += 1
                diffDist = 0
                break
            elif (instr not in line):
                i += 1
            else:
                break
print("The robot could travel up to " + str(dist2))


    