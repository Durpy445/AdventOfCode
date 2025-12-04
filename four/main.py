Map = []

with open("four/input.txt") as f:
  x = 0
  for line in f:
    y= 0
    Map.insert(x,[])
    for char in line:
        if char == "@":
            
            Map[x].insert(y,1)
        if char == ".":
            Map[x].insert(y,0)
        y += 1
    x+=1



def CheckInBounds(Map,x,y):
    if x >= 0 and x < len(Map):
        if y >= 0 and y < len(Map[x]) :
            return True
    return False
Total = 0
for x in range(len(Map)):
    #print(Map[x])
    for y in range(len(Map[x])):
        #print(Map[x][y])
        
        Surrounding = 0
        Test = 0
        if Map[x][y] == 1:
            #print(x,y)
            for i in range(-1,2):
                for j in range(-1,2):
                    if not (i == 0 and j == 0):
                        
                        newX = x + i
                        newY = y + j
                        #print(newX,newY)
                        if CheckInBounds(Map,newX,newY):
                            #print(Map[newX][newY])
                            Surrounding += Map[newX][newY]
                            Test += 1
            #print("Test",Test)
            #print("Sourounding = ",Surrounding)
            if Surrounding < 4:
                Total += 1
            #print("\nAAAAA\n")

print(Total)
