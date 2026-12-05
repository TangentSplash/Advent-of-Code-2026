from math import ceil


PATH = "Day 4/input.txt"

UNKNOWN = '?'


input = open(PATH, 'r')

barcodes = input.readlines()
totalCost = 0

for barcode in barcodes:
    barcode = barcode.replace('\n','')
    unknown = barcode.count(UNKNOWN)
    length = len(barcode)
    defined = length - unknown
    
    characters = set(barcode)
    if characters.__contains__(UNKNOWN):
        characters.remove(UNKNOWN)
    uniqueChars = len(characters)
    
    if (defined == 0 or uniqueChars == 1 ):
        totalCost += 1
        continue
    done = False
    for charsInPattern in range(uniqueChars,length):   # Iterate through different pattern lengths
        possiblyValid = True
        for step in range(charsInPattern):   # Iterate through the parts of the pattern         
            subset = barcode[step:length:charsInPattern]
            partialUnique = set(subset)
            if partialUnique.__contains__(UNKNOWN):
                partialUnique.remove(UNKNOWN)
            if len(partialUnique) > 1:
                possiblyValid = False
                break
        
        if (possiblyValid):
            print(charsInPattern)
            totalCost += charsInPattern
            done = True
            break
    if (not done):
        totalCost += length
        print("Required full length pattern for " + barcode)
        
    print(barcode)
    
print("Total cost is " + str(totalCost))