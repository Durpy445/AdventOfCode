zeros = 0
currentnum = 50


with open("one/input.txt") as f:
  for line in f:
    line = str(line)
    Char = line[0]
    if Char == "R":
        num = line.split("R")[1]
        num = num.split("\n")[0]
        num = int(num)
        currentnum = (currentnum + num) % 100
        if currentnum == 0:
            zeros += 1
        
    elif Char == "L":
        num = line.split("L")[1]
        num = num.split("\n")[0]
        num = int(num)
        currentnum = (currentnum - num) % 100
        if currentnum == 0:
            zeros += 1


print(zeros)