class Light():
    def __init__(self, id):
        self.id = int(id)
        self.connected: list[Light] = list()
        self.numConnected = 0
        self.edge = False
    
    def connect(self,light):
        self.connected.append(light)
        self.numConnected += 1
        
    # def __eq__(self, value):
    #     return self.id == value
    
    # def __hash__(self):
    #     return self.id
    
    def getNumConnected(self):
        return self.numConnected
    
    def markEdge(self):
        self.edge = True
        
    def isEdge(self):
        return self.edge
    
    def getInternalConnection(self):
        for connected in self.connected:
            if not connected.isEdge():
                return connected    # Only connected to one light closer to the centre
        return "Corner"
            
    def getID(self):
        return self.id