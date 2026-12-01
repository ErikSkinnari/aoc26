def readInput(filename):
    fileContent = []
    file = open(filename, "r")
    for line in file:
        if line != "\n":
            fileContent.append(line.strip())
    return fileContent


def printLines(lines):
    for line in lines:
        print(line)
