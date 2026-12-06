from Light import Light

PATH = "Day 6/input.txt"

input = open(PATH, 'r')

manual = input.readlines()

lights = {}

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
        
    for connectedID in connectedLightIDs:
        connectedID = int(connectedID)
        if connectedID not in lights:
            connected = Light(connectedID)
            lights[connectedID] = connected
        else:
            connected = lights[connectedID]
        currentLight.connect(connected)
        connected.connect(currentLight)

lights = list(lights.values())
corners     = [light for light in lights if light.getNumConnected() == 2] # Don't connect to anything internal
newEdges    = [light for light in lights if light.getNumConnected() == 3]
internal    = [light for light in lights if light.getNumConnected() == 4]

for corner in corners: corner.markEdge()

while len(newEdges) > 1:
    edges = newEdges
    
    for edge in edges: edge.markEdge()
    newEdges = set([edge.getInternalConnection() for edge in edges])
    if "Corner" in newEdges : newEdges.remove("Corner") # This edge piece is a corner and doesn't connect internally, drop it

    
print(f"The centre light is {newEdges.pop().getID()}")
        