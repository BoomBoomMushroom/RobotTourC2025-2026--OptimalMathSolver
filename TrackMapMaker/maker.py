
# 200cm x 250cm
# each block is 50cm
#   /--200cm--\
#   [] [] [] []  \
#   [] [] [] []   |
#   [] [] [] []   | 250cm
#   [] [] [] []   |
#   [] [] [] []  /

MAP_WIDTH = 4
MAP_HEIGHT = 5

from typing import Literal

class WallItem:
    def __init__(self, item: Literal["Empty", "Bottle", "Wall"]):
        if item == None: item = "Empty"
        self.item = item
    
    def __str__(self):
        return self.item

class MapCell:
    def __init__(self, gateId:str=""):
        self.gateId = gateId
        self.isStart = False
        self.isEnd = False
        self.north = WallItem("Empty")
        self.east = WallItem("Empty")
        self.south = WallItem("Empty")
        self.west = WallItem("Empty")
    
    def setDirection(self, dir:str, item:WallItem=WallItem("Empty")):
        if dir == "N": self.north = item
        if dir == "E": self.east = item
        if dir == "S": self.south = item
        if dir == "W": self.west = item
        
    def __str__(self, overrideGateId:str=None):
        gateId = self.gateId
        if gateId == "": gateId = " "
        if self.isStart: gateId = "s"
        if self.isEnd: gateId = "e"
        
        if overrideGateId != None: gateId = overrideGateId
        
        return f"[{gateId}]"

initMap = []
for i in range(0, MAP_WIDTH*MAP_HEIGHT):
    initMap.append( MapCell("") )

def printMap(highlight:int=-1):
    for i,cell in enumerate(initMap):
        cellStr = str(cell)
        if i==highlight:
            cellStr = cell.__str__("*")
        if highlight == -2:
            cellStr = cell.__str__(str(i).zfill(2))
        
        print(f"{cellStr} ", end="")
        if i % MAP_WIDTH == MAP_WIDTH-1: print("\n", end="")

#printMap(0)

def getItem(char:str=""):
    if char == "B": return WallItem("Bottle")
    elif char == "W": return WallItem("Wall")
    return WallItem("Empty")

def askQuestions(index:int=0):
    prompt = "Is there a Bottle (B), a Wall (W) or Neither (N) on the "
    north = input(prompt + "North side? ")
    east = input(prompt + "East side? ")
    south = input(prompt + "South side? ")
    west = input(prompt + "West side? ")
    
    cell: MapCell = initMap[index]
    cell.setDirection("N", getItem(north))
    cell.setDirection("E", getItem(east))
    cell.setDirection("S", getItem(south))
    cell.setDirection("W", getItem(west))
    initMap[index] = cell

printMap(-2)
start = int(input("Number that is the START "))
end = int(input("Number that is the END "))

initMap[start].isStart = True
initMap[end].isEnd = True
letterIndex = 0
letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
while True:
    id = letters[letterIndex]
    index = input(f"Number that is Gate {id}; blank for none: ")
    if index != "": initMap[int(index)].gateId = id
    else: break
    
    letterIndex += 1

for i in range(0, MAP_WIDTH*MAP_HEIGHT):
    printMap(i)
    askQuestions(i)


printMap()
