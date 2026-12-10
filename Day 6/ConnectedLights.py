from copy import copy, deepcopy
from math import sqrt
from Light import Light

#PATH = "Day 6/inputtest.txt"
PATH = "Day 6/input.txt"

input = open(PATH, 'r')

manual = input.readlines()

lights = {}

one = None
two = None
three = None
twentysix = None

XONE    = 47
YONE    = 30
XTWO    = 29
YTWO    = 59
XTHREE  = 56
YTHRRE  = 35

LOOKINGFOR = 2026

# Test Locations
#XONE    = 11
#YONE    = 20
#XTWO    = 10
#YTWO    = 22
#XTHREE  = 12
#YTHRRE  = 20

def setPos(id, light):
    global one, two, three, twentysix
    
    if id == 1:
        light.setPos(XONE, YONE)
        one = light
    elif id == 2:
        light.setPos(XTWO, YTWO)
        two = light
    elif id == 3:
        light.setPos(XTHREE, YTHRRE)
        three = light
    elif id == 2026:
        twentysix = light

for line in manual:
    line = line.split('-')
    id = int(line[0])
    
    connectedLightIDs = line[1].split(',')
    
    if id not in lights:
        currentLight = Light(id)
        lights[id] = currentLight
        # lights.add(currentLight)
    else:
        currentLight = lights[id]
        
    setPos(id, currentLight)
        
    for connectedID in connectedLightIDs:
        connectedID = int(connectedID)
        if connectedID not in lights:
            connected = Light(connectedID)
            lights[connectedID] = connected
        else:
            connected = lights[connectedID]
        currentLight.connect(connected)
        connected.connect(currentLight)
        setPos(connectedID, connected)

lights = list(lights.values())
corners     = [light for light in lights if light.getNumConnected() == 2] # Don't connect to anything internal
newEdges    = [light for light in lights if light.getNumConnected() == 3]
internal    = [light for light in lights if light.getNumConnected() == 4]

depth = 0
for corner in corners: corner.markEdge(0)
for corner in corners: corner.isCorner()

while len(newEdges) > 1:
    edges = newEdges
    
    for edge in edges: edge.markEdge(depth)
    newEdges = set([edge.getInternalConnection() for edge in edges])
    if "Corner" in newEdges : newEdges.remove("Corner") # This edge piece is a corner and doesn't connect internally, drop it
    depth +=1
    
centre = newEdges.pop()
centre.setCentre(depth)


print(f"The centre light is {centre.getID()}")

twentySixDepth = twentysix.getDepth()
centreDepth = depth

def getRadius(point):
    pointDepth = point.getDepth()
    light = point
    while not light.isCornerOrCenter():
        light = light.getBelow()
    cornerDepth = light.getDepth()
    pointCircleRadius = sqrt((((cornerDepth-pointDepth)+(centreDepth-cornerDepth))**2)+((centreDepth-cornerDepth)**2))
    return pointCircleRadius

r_1 = getRadius(one)
r_2 = getRadius(two)
r_3 = getRadius(three)
print(r_1,r_2,r_3)

x_1 = XONE
x_2 = XTWO
x_3 = XTHREE
y_1 = YONE
y_2 = YTWO
y_3 = YTHRRE

y_intersect = int(((((r_1**2 - x_1**2 - y_1**2) - (r_2**2 - x_2**2 - y_2**2))*(x_2 - x_3)) - (((r_3**2 - x_3**2 - y_3**2)  - (r_2**2 - x_2**2 - y_2**2)))*(x_2 - x_1)) / (2*(((y_2 - y_1)*(x_2 - x_3)) - ((y_2 - y_3)*(x_2 - x_1)))))

print(y_intersect)

x_intersect = int(((r_1**2 - x_1**2 - y_1**2) - (r_2**2 - x_2**2 - y_2**2) - (2*y_intersect *(y_2 - y_1))) / (2*(x_2 - x_1)))
print(x_intersect)

centre.setPos(x_intersect, y_intersect)
oneDepth = one.getDepth()
twoDepth = two.getDepth() # Point 2 is closest to centre and 2026 depth - using just this point
threeDepth = three.getDepth()

# path = [centre]

# connection = centre.connected[0]
# depth = connection.getDepth()
# newConnection = connection
# while depth != twoDepth:
#     newConnection = newConnection.getAbove()
#     path.append(newConnection)
#     depth = newConnection.getDepth()
# path.append("Corner")
    
# connection = newConnection
# oldConnection = connection
# while newConnection.getID() != 2:
#     newConnection = connection.getBeside(oldConnection)
#     oldConnection = connection
#     connection = newConnection
#     path.append(newConnection)
#     if newConnection.isCorner():
#         path.append("Corner")
        
# if path.count("Corner") == 1:
#     pass
# else:
#     print("Yikes.....")
# print()

class gridNavigator:
    def __init__(self, light, optionUp, goUp):
        self.x, self.y = light.getPos()
        self.depth = light.getDepth()
        self.light = light
        self.optionUp = optionUp
        self.goUp = goUp
        self.upFromCentre = 0
        self.parent = self
        self.acrossFromCentre = 0
        self.active = True
        
    def setAcross(self, optionAcross, parent, lookingFor):
        self.goUp = False
        self.optionAcross = optionAcross
        self.oldLight = self.light
        self.parent = parent
        self.lookingFor = lookingFor
        
    def step(self):
        if self.goUp:
            self.stepUp()
        else:
            if (len(found) > 0):
                lookingFor = set(self.lookingFor)
                lookingFor = list(lookingFor - found)
                if len(lookingFor) == 0:
                    self.active == False
                    activeNavigators.remove(self)
                    return
            self.stepAcross()
            
    def __copy__(self):
        _copy = gridNavigator(self.light, 0, 0)
        _copy.x = self.x
        _copy.y = self.y
        _copy.depth = self.depth
        _copy.upFromCentre = self.upFromCentre
        _copy.optionUp = self.optionUp
        return _copy
            
    def stepUp(self):
        self.light = self.light.getAbove(self.optionUp)
        self.depth = self.light.getDepth()
        self.upFromCentre += 1
        if (self.depth == furthestToGo):
            newNavigator = copy(self)
            newNavigator.setAcross(0, self.parent, intrestingDepths[self.depth]) # Something or other like a parent to see which navigator is on 2026 and other point.....?
            activeNavigators.append(newNavigator)
            navigators.append(newNavigator)
            self.setAcross(1,self.parent, intrestingDepths[self.depth])
        elif self.depth in intrestingDepths.keys():
            newNavigator1 = copy(self)
            newNavigator1.setAcross(0, self.parent,intrestingDepths[self.depth])
            activeNavigators.append(newNavigator1)
            navigators.append(newNavigator1)
            
            newNavigator2 = copy(self)
            newNavigator2.setAcross(1, self.parent,intrestingDepths[self.depth])
            activeNavigators.append(newNavigator2)
            navigators.append(newNavigator2)
    
    def stepAcross(self):
        newLight = self.light.getBeside(self.optionAcross,self.oldLight)
        self.acrossFromCentre += 1
        if newLight == self.light:
            print("Hit Corner")
            self.active = False
            activeNavigators.remove(self)
            return
        
        self.oldLight = self.light
        self.light = newLight
        id = self.light.getID()
        if id == 1 or id == 2 or id == 3 or id == 2026:
            print(f"ID: {id}, Up: {self.upFromCentre}, Up Option: {self.optionUp}, Across: {self.acrossFromCentre}, Across Option: {self.optionAcross}")
            self.active = False
            activeNavigators.remove(self)
            found.add(id)
            foundPaths[id] = self
            
            
    def __repr__(self) -> str:
        return f"Navigator, depth {self.depth}, Up {self.upFromCentre}, across {self.acrossFromCentre}"
    
    def getUpOption(self):
        return self.optionUp

# Navigate the path out and find the 3 points & 2026 - find what the best path might be
# def NavigateUp(light,option,path):
#     newConnection = light.getAbove(option)
#     path.append(newConnection)
#     depth = newConnection.getDepth()
#     if (depth >= oneDepth or depth >= twoDepth or depth >= threeDepth):
#         if (depth == oneDepth): # One and 3 are same depth for my input, so just ignoring 3....
#             pass
#         if (depth == twoDepth):
#             pass
#         else:
#             NavigateUp(newConnection,option,path.copy())
            

# givenPointDepths = set([oneDepth, twoDepth, threeDepth])
# intrestingDepths = copy(givenPointDepths)
# intrestingDepths.add(twentySixDepth)

# Just thrown together
intrestingDepths = {}
intrestingDepths[oneDepth] = [1,3]
intrestingDepths[twoDepth] = [2]
intrestingDepths[twentySixDepth] = [2026]
furthestToGo = min(intrestingDepths.keys())

found = set()

navigators = [gridNavigator(centre,i,True) for i in range(4)]
activeNavigators = copy(navigators)

foundPaths = {}

while len(found) != 4: 
    for navigator in activeNavigators: 
        navigator.step()  

upOption = foundPaths[2026].getUpOption()




# # scipy intersection point optimisation
# from scipy.optimize import least_squares

# def intersectionPoint(p1,p2,p3):

#     x1, y1, dist_1 = (p1[0], p1[1], p1[2])
#     x2, y2, dist_2 = (p2[0], p2[1], p2[2])
#     x3, y3, dist_3 = (p3[0], p3[1], p3[2])

#     def eq(g):
#         x, y = g

#         return (
#             (x - x1)**2 + (y - y1)**2 - dist_1**2,
#             (x - x2)**2 + (y - y2)**2 - dist_2**2,
#             (x - x3)**2 + (y - y3)**2 - dist_3**2)

#     guess = (x1, y1 + dist_1)

#     ans = least_squares(eq, guess, ftol=None, xtol=None)

#     return ans

# ans = intersectionPoint((0,0,1),(2,0,1),(1,-1,1))

# (x - x_0)^2 + (y - y_0)^2 = r^2 # Equation of a circle

# x^2 = {r_1^2 - x_1^2 - y_1^2} + 2x x_1 - y^2 + 2y y_1
# x^2 = {r_2^2 - x_2^2 - y_2^2} + 2x x_2 - y^2 + 2y y_2

# {r_1^2 - x_1^2 - y_1^2} - {r_2^2 - x_2^2 - y_2^2} = 2x x_2 + 2y y_2 - 2x x_1 - 2y y_1
# ({r_1^2 - x_1^2 - y_1^2} - {r_2^2 - x_2^2 - y_2^2} - 2y {y_2 - y_1}) / 2{x_2 - x_1} = x

# ({r_3^2 - x_3^2 - y_3^2} - {r_2^2 - x_2^2 - y_2^2} - 2y {y_2 - y_3} ) / 2 {x_2 - x_3} = x

# ({r_1^2 - x_1^2 - y_1^2} - {r_2^2 - x_2^2 - y_2^2})(x_2 - x_3) 
# - ({r_3^2 - x_3^2 - y_3^2}  - {r_2^2 - x_2^2 - y_2^2})(x_2 - x_1) =  2y ({y_2 - y_3}{x_2 - x_1} -{y_2 - y_1}{x_2 - x_3})

# [({r_1^2 - x_1^2 - y_1^2} - {r_2^2 - x_2^2 - y_2^2})(x_2 - x_3) 
# - ({r_3^2 - x_3^2 - y_3^2}  - {r_2^2 - x_2^2 - y_2^2})(x_2 - x_1)] / 2({y_2 - y_3}{x_2 - x_1} -{y_2 - y_1}{x_2 - x_3})
# = y_intersect
