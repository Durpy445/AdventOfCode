
total = 0
with open("three/input.txt") as f:
  for line in f:
    line = str(int(line))
    biggestnum = 0
    biggestindex = 0
    for index in range(len(line)):
        char = line[index]
        if int(char) > biggestnum:
           biggestnum = int(char)
           biggestindex = index
    biggestleft = 0
    leftindex = 0
    for index in range(biggestindex):
       char = line[index]
       if int(char) > biggestleft:
          leftindex = index
          biggestleft = int(char)
    biggestright = 0
    rightindex = 0 
    for index in range(biggestindex +1,len(line)):
       char = line[index]
       if int(char) > biggestright:
          rightindexindex = index
          biggestright = int(char)

    lefttotal = 0
    righttotal = 0
    if biggestleft != 0:
        lefttotal = str(biggestleft) + str(biggestnum)
    if biggestright != 0:
        righttotal = str(biggestnum) + str(biggestright)
    print(line)
    print("Biggest",biggestindex)
    print("Left",lefttotal)
    print("Right",righttotal)
    if int(lefttotal) > int(righttotal):
       total += int(lefttotal)
    else:
       total += int(righttotal)
    
print(total)
    


