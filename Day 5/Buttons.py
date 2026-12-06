from math import floor


class Button():
    def __init__(self, A=0, B=0):
        self.A = int(A)
        self.B = int(B)
    
    def press(current):
        print("Error - No function defined")
        return current
    
class appendButton(Button):
    def press(self, current):
        new = int(str(current) + str(self.A))
        return new
    
    def __repr__(self) -> str:
        return f"Append {self.A}"
    
class multiplyButton(Button):        
    def press(self, current):
        new = current * self.A
        return new
    
    def __repr__(self) -> str:
        return f"Multiply {self.A}"
    
class divideButton(Button):        
    def press(self, current):
        new = floor(current / self.A)
        return new
    
    def __repr__(self) -> str:
        return f"Divide {self.A}"
    
class replaceButton(Button):
    def press(self, current):
        new = int(str(current).replace(str(self.A),str(self.B)))
        return new
    
    def __repr__(self) -> str:
        return f"Replace {self.A} -> {self.B}"
    
class octalButton(Button):
    def press(self, current):
        octal = oct(current)
        new = int(str(octal)[2:])   # Hacky remove of leading 0o
        return new
    
    def __repr__(self) -> str:
        return "Octal"
    
class backspaceButton(Button):
    def press(self, current):
        if(current > 9):
            new = int(str(current)[:-1])
            return new
        return 0
    
    def __repr__(self) -> str:
        return "Backspace"