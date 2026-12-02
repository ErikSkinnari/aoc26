import utils

waypoints = [ "r", "o", "y", "g", "b", "v" ]
currentWaypoint = "start"

# Sort instructions in a new way. 
# waypoints = [ "r", "o", "y", "g", "b", "v" ]
# first is r, and then all r's, the furthest travel from the last r is to v.
# then v to b, b to g, g to y and lastly y to o.
# "rvbgyo"
# rrbbyy
# 0 => r, 6 steps
#r => r, 6 steps,
#r => b, 4 steps,
#b => b, 6 steps,
#b => y, 4 steps,
#y => y, 6 steps


def traverseToWaypoint(waypoint):
    global currentWaypoint
    travelDistance = 0
    if currentWaypoint == "start":
        print("start")
        currentWaypointIndex = 0
    else:
        currentWaypointIndex = waypoints.index(currentWaypoint)

    currentWaypoint = waypoint

    #print("currentWaypointIndex", currentWaypointIndex)
    newWaypointIndex = waypoints.index(waypoint)
    #print("newWaypointIndex", newWaypointIndex)


    if newWaypointIndex > currentWaypointIndex:
        travelDistance = newWaypointIndex - currentWaypointIndex
        print("traveling up to higher index x steps: ", newWaypointIndex - currentWaypointIndex)
    else:
        travelDistance = (len(waypoints) - currentWaypointIndex) + newWaypointIndex

    print("Travel distance: ", travelDistance)
    return travelDistance

instructions = utils.readInput("input")[0]
optimalWaypointOrder = "rvbgyo"

sortedInstructions = "".join(sorted(instructions, key=lambda instructions: [optimalWaypointOrder.index(i) for i in instructions]))
#print("instructions")
#print(instructions)
#print("sorted instructions")
#print(sortedInstructions)
#print("end of setup")


distanceTravelled = 0

for index in range(len(sortedInstructions)):
    #print("len")
    #print(len(instructions))
    instruction = sortedInstructions[index]
    #print("instruction")
    #print(instruction)
    #print("index")
    #print(index)
    #print("index of current waypoint")
    #print(waypoints.index(instruction))

    stepsTraversed = traverseToWaypoint(instruction)
    #print("stepsTraversed: ", stepsTraversed)
    distanceTravelled = distanceTravelled + stepsTraversed

print("Distance travelled: ", distanceTravelled)
