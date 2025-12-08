Beams = []
Splits = []
Total = 0

with open("seven/input.txt") as f:
  index = 0
  for line in f:
    Splits.insert(index,[])
    if index == 0:
        index2 = 0
        for char in line:
            if char == "S":
                Beams.append(index2) 
            index2 += 1
    else:
        index2 = 0
        for char in line:
            if char == "^":
                Splits[index].append(index2)
            index2 += 1
    index += 1


for layer in Splits:
    newBeam = []
    for Beam in Beams:
        if Beam in layer:
            Total +=1
            if Beam - 1 not in newBeam:
                newBeam.append(Beam - 1)
            if Beam + 1 not in newBeam:
                newBeam.append(Beam + 1)
        else:
            if Beam not in newBeam:
                newBeam.append(Beam)
    Beams = newBeam

print(Total)
            