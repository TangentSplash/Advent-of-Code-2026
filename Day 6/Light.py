class Light():
    def __init__(self, id):
        self.id = int(id)
        self.connected: list[Light] = list()
        self.numConnected = 0
        self.edge = False
        self.corner = False
        
        self.x = -1
        self.y = -1
        self.depth = -1
        self.positioned = False
        self.centre = False
    
    def connect(self,light):
        self.connected.append(light)
        self.numConnected += 1
    
    def getNumConnected(self):
        return self.numConnected
    
    def markEdge(self,depth):
        self.edge = True
        self.depth = depth
        
    def isEdge(self):
        return self.edge
    
    def getInternalConnection(self):
        for connected in self.connected:
            if not connected.isEdge():
                return connected    # Only connected to one light closer to the centre
        self.corner = True
        return "Corner"
            
    def getID(self):
        return self.id
    
    def setPos(self, x, y):
        self.x = x
        self.y = y
        self.positioned = True
        
    def getDepth(self):
        return self.depth
    
    def isCornerOrCenter(self):
        return self.corner or self.centre
    
    def setCentre(self, depth):
        self.depth = depth
        self.centre = True
        
    def isCorner(self):
        self.corner = True
        
    def getBelow(self):
        for connected in self.connected:
            if connected.getDepth() > self.depth:
                return connected
        return self
    
    def getAbove(self,option):
        options = [connected for connected in self.connected if connected.getDepth() < self.depth]
        if len(options) > 0:
            option = min(len(options)-1, option)
            return options[option]
        return self
    
    def getBeside(self, option, oldConnect):
        options = [connected for connected in self.connected if (connected.getDepth() == self.depth and connected != oldConnect)]
        if len(options) == 0:
            print("Major Error")
            return self
        elif len(options) == 1:
            if options[0].isCorner():
                print("Corner")
                return self
            else:
                return options[0]
        else:
            return options[option]
    
    def getPos(self):
        return self.x, self.y