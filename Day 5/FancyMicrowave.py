import re
from Buttons import *

PATH = "Day 5/input.txt"
MAX_BUTTONS = 3

def readInput():
    input = open(PATH, 'r')

    buttonsStrings = input.readline()
    buttonsStrings = buttonsStrings.split(" ")
    for buttonString in buttonsStrings:
        buttonString = buttonString.replace('[','').replace(']','')
        buttonElements = re.split('(\*|/|->)', buttonString)
        match buttonElements:
            case ["oct"]:
                buttons.append(octalButton())
            case ["bksp"]:
                buttons.append(backspaceButton())
            case [A]:
                buttons.append(appendButton(A))
            case ['',"*", A]:
                buttons.append(multiplyButton(A))
            case ['',"/", A]:
                buttons.append(divideButton(A))
            case [A, "->", B]:
                buttons.append(replaceButton(A,B))
            case _:
                print(f"Case {buttonElements} not matched")
    
def press3ButtonsTotal(display, numPressed):
    for button in buttons:
        newDisplay = button.press(display)
        # If new display value, or more efficient way to reach that display
        if (newDisplay not in valuesSeen.keys()) or (numPressed+1 < valuesSeen[newDisplay]): 
            valuesSeen[newDisplay] = numPressed+1
            if (numPressed+1 < MAX_BUTTONS):
                press3ButtonsTotal(newDisplay, numPressed+1)
                
def pressManyButtons(display):  # Recursion Depth hit, try stateless loop instead
    for button in buttons:
        newDisplay = button.press(display)
        if newDisplay not in valuesSeenAnyNumPress:
            valuesSeenAnyNumPress.add(newDisplay)
            pressManyButtons(newDisplay)
                
buttons: list[Button] = list()  
valuesSeen = {} # Key of displays seen, value of presses to get there                           
valuesSeen[0] = 0

readInput()
press3ButtonsTotal(0,0)

sumOfDisplays = sum(valuesSeen.keys())   
print(f"The sum is {sumOfDisplays}")

# Clear memory
valuesSeen = 0

valuesSeenAnyNumPress = set()
valuesSeenAnyNumPress.add(0)
displaysToPushFrom = [0]
#buttons = sorted(buttons, key=lambda x: x.priority)

#pressManyButtons(0)
while (len(displaysToPushFrom) > 0):
    display = displaysToPushFrom.pop(0)
    for button in buttons:
        newDisplay = button.press(display)
        if (newDisplay != display) and (newDisplay not in valuesSeenAnyNumPress):
            valuesSeenAnyNumPress.add(newDisplay)
            displaysToPushFrom.append(newDisplay)
        

sumOfDisplaysAnyNum = sum(valuesSeenAnyNumPress)   
print(f"The sum of all possible is {sumOfDisplaysAnyNum}")
