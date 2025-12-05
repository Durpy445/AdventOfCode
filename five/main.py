Ranges = []
Total = 0

with open("five/input.txt") as f:
  for line in f:
    if "-" in line:
      Split = line.split("-")
      num1 = Split[0]
      num2 = Split[1].split("\n")[0]
      Ranges.append([int(num1),int(num2)])
    else:
      if line != "\n":
        Num = int(line)
        yes = False
        for Range in Ranges:
          if Num > Range[0] and Num < Range[1]:
            yes = True
        if yes == True:
          Total +=1 
          
print(Total)