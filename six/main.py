Problems = []
index = 0
total = 0
with open("six/input.txt") as f:
    for line in f:
        Problems.insert(index, [])
        currentLine = Problems[index]
        SplittedLine = line.split(" ")
        for Item in SplittedLine:
            if Item != "" and Item != "\n":
                currentLine.append(Item)
                pass
        currentLine[len(currentLine) - 1] = currentLine[len(currentLine) - 1].split(
            "\n"
        )[0]
        index += 1

for problemId in range(len(Problems[0])):
    running = 0
    for ColumnIndex in range(len(Problems) - 1):
        currentNum = int(Problems[ColumnIndex][problemId])
        if running == 0:
            running = currentNum
        elif Problems[len(Problems) - 1][problemId] == "*":
            running *= currentNum
        else:
            running += currentNum

    total += running

print(total)
