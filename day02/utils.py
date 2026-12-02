def readInput(filename):
    with open(filename) as file:
        return file.read().splitlines()

def printLines(lines):
    for line in lines:
        print(line)

