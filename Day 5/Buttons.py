from math import floor


class Button():
    def __init__(self, A, B):
        self.A = int(A)
        self.B = int(B)
    
    def press(self, current, new):
        if new < 10000:
            return new
        return current
    
class octalButton(Button):
    def __init__(self, A=0, B=0):
        self.priority = 1
        super().__init__(A, B)
        
    def press(self, current):
        octal = oct(current)
        new = int(str(octal)[2:])   # Hacky remove of leading 0o
        return super().press(current,new)
    
    def __repr__(self) -> str:
        return "Octal"
    
class multiplyButton(Button): 
    def __init__(self, A, B=0):
        self.priority = 2
        super().__init__(A, B)
               
    def press(self, current):
        new = current * self.A
        return super().press(current,new)
    
    def __repr__(self) -> str:
        return f"Multiply {self.A}"
    
class appendButton(Button):
    def __init__(self, A, B=0):
        self.priority = 3
        super().__init__(A, B)
        
    def press(self, current):
        new = int(str(current) + str(self.A))
        return super().press(current,new)
    
    def __repr__(self) -> str:
        return f"Append {self.A}"
    
class replaceButton(Button):
    def __init__(self, A, B):
        self.priority = 4
        super().__init__(A, B)
        
    def press(self, current):
        new = int(str(current).replace(str(self.A),str(self.B)))
        return super().press(current,new)
    
    def __repr__(self) -> str:
        return f"Replace {self.A} -> {self.B}"
    
class divideButton(Button): 
    def __init__(self, A, B=0):
        self.priority = 5
        super().__init__(A, B)
              
    def press(self, current):
        new = floor(current / self.A)
        return super().press(current,new)
    
    def __repr__(self) -> str:
        return f"Divide {self.A}"
    
class backspaceButton(Button):
    def __init__(self, A=0, B=0):
        self.priority = 6
        super().__init__(A, B)
        
    def press(self, current):
        if(current > 9):
            new = int(str(current)[:-1])
            return super().press(current,new)
        return 0
    
    def __repr__(self) -> str:
        return "Backspace"
