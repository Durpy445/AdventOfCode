total = 0
file = open("two/input.txt")
bigstring = file.read()
bigList = bigstring.split(",")
for smallString in bigList:
    splitString = smallString.split("-")
    num1 = splitString[0]
    num2 = splitString[1]
    if "\n" in num2:
        num2 = num2.split("\n")[0]
    num1 = int(num1)
    num2 = int(num2)
    for num in range(num1,num2 +1):
        num = str(num)
        length = len(num)
        if length % 2 == 0:
            half = int(length/2)
            if num[0:half] == num[half: length]:
                total += int(num)
    
print("total",total)

    
