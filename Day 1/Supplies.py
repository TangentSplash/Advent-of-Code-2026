PATH = "Day 1/input.txt"

input = open(PATH, 'r')

lines = input.readlines()
uniqueIDs = set(lines)
most_common = [0,0,0]
least_common = [0,0,0]

for i in range (0,3):
    most_common[i] = max(uniqueIDs, key=lines.count)
    uniqueIDs.remove(most_common[i])
    
answer = int(most_common[0]) * int(most_common[1]) * int(most_common[2])
print("The part 1 answer is " + str(answer))


for i in range(0,3):
    least_common[i] = min(uniqueIDs, key=lines.count)
    uniqueIDs.remove(least_common[i])
    
answer = int(least_common[0]) * int(least_common[1]) * int(least_common[2])
print("The answer to part 2 is " + str(answer))
