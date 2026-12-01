PATH = "Day 1/input.txt"

input = open(PATH, 'r')

lines = input.readlines()
uniqueIDs = set(lines)
most_common = [0,0,0]

for i in range (0,3):
    most_common[i] = max(uniqueIDs, key=lines.count)
    uniqueIDs.remove(most_common[i])
    
answer = int(most_common[0]) * int(most_common[1]) * int(most_common[2])
print("The answer is " + str(answer))
