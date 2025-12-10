Junctions = []
Assigned = {}
JuncIdRunner = 0
IdRunner = 0
Circuits = []
total = 1

import math
with open("eight/input.txt") as f:
  for line in f:
    splitted = line.split(",")
    splitted[2] = splitted[2].split("\n")[0]
    Junctions.append([int(splitted[0]),int(splitted[1]),int(splitted[2]),JuncIdRunner])
    JuncIdRunner += 1

def GetDistance(Junc1,Junc2):
  x = (Junc1[0] - Junc2[0])
  y = (Junc1[1] - Junc2[1])
  z = (Junc1[2] - Junc2[2])

  return math.sqrt(x**2 + y**2 + z**2)


for Junction in Junctions:
  if Junction[3] not in Assigned:
    closest = None
    closestDistance = math.inf
    for Attempt in Junctions:
      if Attempt != Junction and GetDistance(Junction,Attempt) < closestDistance:
        closestDistance = GetDistance(Junction,Attempt)
        closest = Attempt
    if closest[3] not in Assigned:
      Circuit = [closest,Junction]
      Assigned[closest[3]] = IdRunner
      Assigned[Junction[3]] = IdRunner
      Circuits.append(Circuit)
      IdRunner += 1
    else:
      CircuitId = Assigned[closest[3]]
      Assigned[Junction[3]] = CircuitId
      Circuits[CircuitId].append(Junction)


one = 0
two = 0
three = 0

total=[]
for circuit in Circuits:
    total.append(len(circuit))
total.sort()
print(total)