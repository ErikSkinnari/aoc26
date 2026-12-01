import math
import utils

input = utils.readInput("input")

def handleItems():
    for line in input:
        if line not in items:
            items[line] = 1
        else:
            items[line] = items[line] + 1

def sortItemsByIntValues(items):
    sortedItems = sorted(items.items(), key=lambda x: int(x[1]))
    return sortedItems


items = dict()
handleItems()
items = sortItemsByIntValues(items)

lastThreeItems = items[-3:]
utils.printLines(lastThreeItems)

result = 1
inventoryCountLastThreeItems = []
for value in lastThreeItems:
    result = result * int(value[0])
    print(value[0])

print(result)
