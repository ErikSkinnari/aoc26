from functools import total_ordering

import utils

input = utils.readInput("input")
utils.printLines(input)

totalSquares = 0

# For each line, step through all positions and find trees.
# For each tree, check it it is a part of a tree square.
# If the width of the top trees are wider then the remaining part of the grid is deep, skip
# If the tree is the last position on the line, skip
isATree = lambda char : char == "#"

def numberOfTreeSquaresAsTopLeftTreeForPosition(rowIndex, colIndex):
    print("Current position is {}:{}".format(rowIndex, colIndex))
    if rowIndex is len(input) - 1:
        print("Last row, returning 0")
        return 0

    currentRow = input[rowIndex]

    if colIndex is len(currentRow) - 1:
        print("Last col, returning 0")
        return 0

    possibleSquareSizes = []
    for col in range(colIndex + 1, len(currentRow)):
        isTree = isATree(currentRow[col])
        if isTree:
            # save width of possible square
            possibleSquareSizes.append(col - colIndex)
            print("is a tree, and possible top right corner: ", col)
    print(possibleSquareSizes)

    squareCount = 0
    # Now, for all possibleSquares in possibleSquareSizes, check bottom corners
    for possibleSquareSize in possibleSquareSizes:
        if rowIndex + possibleSquareSize > len(input) - 1:
            continue
        if colIndex + possibleSquareSize > len(currentRow) - 1:
            continue

        bottomLeft = input[rowIndex + possibleSquareSize][colIndex]
        bottomRight = input[rowIndex + possibleSquareSize][colIndex + possibleSquareSize]
        print("bl: {}, br: {}".format(bottomLeft, bottomRight))

        if isATree(bottomLeft) and isATree(bottomRight):
            squareCount = squareCount + 1

    print("current positions square count: ", squareCount)
    return squareCount


for rowIndex in range(len(input)):
    row = input[rowIndex]
    for colIndex in range(len(row)):
        treeFound = isATree(row[colIndex])
        if treeFound is True:
            numberOfTreeSquares = numberOfTreeSquaresAsTopLeftTreeForPosition(rowIndex, colIndex)
            totalSquares = totalSquares + numberOfTreeSquares


print("Total number of squares: ", totalSquares)

