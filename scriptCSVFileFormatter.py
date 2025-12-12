
path = input("Where is the file you would like to open located? (file path):\n")
file = open(path, "r", encoding="shiftjis")

ca = file.read()

array = []
currentLine = []
currentSegment = ""
for c in ca:
    if c == "\n":
        array.append(currentLine)
        currentLine = []
    elif c == ",":
        currentLine.append(currentSegment)
        currentSegment = ""
    else:
        currentSegment += c

#print(array)

instArray = []
instArrayInd = 0
isParameterArray = False
currentInstructionLength = 0
currentInstruction = []
maxParameterArrayNum = 0
currentParameterArrayNum = 0
currentParamArray = []
paramArrayIndex = 0
header = True
for a in array:
    if header:
        header = False
        continue
    test = a[3]
    isNum = test[0] == '0' or test[0] == '1' or test[0] == '2' or test[0] == '3' or test[0] == '4' or test[0] == '5' or test[0] == '6' or test[0] == '7' or test[0] == '8' or test[0] == '9'
    if not isParameterArray and isNum and int(test) == 67108864:
        isParameterArray = True
    elif isParameterArray and isNum < 15 and test == "29":
        isParameterArray = False
        instArray[instArrayInd - 1].append(currentParamArray)
        currentParamArray = []
    elif isParameterArray:
        currentParamArray.append(a[3])
    else:
        currentInstruction = [a[1], a[2], a[3]]
        instArray.append(currentInstruction)
        currentInstruction = []
        instArrayInd += 1

#print(instArray)

output = "EventID,EventName,Instruction,Parameters\n"

for i in instArray:
    for a in i:
        if type(a)==list:
            output += "["
            first = True
            for b in a:
                if first:
                    output += "{0}".format(b)
                    first = False
                else:
                    output += " {0}".format(b)
            output += "],"
        else:
            output += "{0},".format(a)
    output += "\n"

#print(output)

pathArray = path.split(".")
outputFileName = pathArray[0] + "_out." + pathArray[1]
outputFile = open(outputFileName, "w", encoding="shiftjis")
n = outputFile.write(output)
outputFile.close()