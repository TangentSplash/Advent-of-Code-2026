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
    
def pressButtons(display, numPressed):
    for button in buttons:
        newDisplay = button.press(display)
        # If new display value, or more efficient way to reach that display
        if (newDisplay not in valuesSeen.keys()) or (numPressed+1 < valuesSeen[newDisplay]): 
            valuesSeen[newDisplay] = numPressed+1
            if (numPressed+1 < MAX_BUTTONS):
                pressButtons(newDisplay, numPressed+1)
                
buttons: list[Button] = list()  
valuesSeen = {} # Key of displays seen, value of presses to get there                           
valuesSeen[0] = 0

readInput()
pressButtons(0,0)

sumOfDispalys = sum(valuesSeen)   
print(f"The sum is {sumOfDispalys}")