import utils

waypoints = [ "r", "o", "y", "g", "b", "v" ]
currentWaypoint = "start"

def traverseToWaypoint(waypoint):
    global currentWaypoint
    if currentWaypoint == "start":
        currentWaypoint = waypoint
        return waypoints.index(waypoint)

    currentWaypointIndex = waypoints.index(currentWaypoint)
    #print("currentWaypointIndex", currentWaypointIndex)
    newWaypointIndex = waypoints.index(waypoint)
    #print("newWaypointIndex", newWaypointIndex)

    if newWaypointIndex > currentWaypointIndex:
        currentWaypoint = waypoint
        return newWaypointIndex - currentWaypointIndex

    currentWaypoint = waypoint
    return (len(waypoints) - currentWaypointIndex) + (newWaypointIndex)

instructions = utils.readInput("input")[0]
utils.printLines(instructions)
distanceTravelled = 0

for index in range(len(instructions)):
    #print("len")
    #print(len(instructions))
    instruction = instructions[index]
    #print("instruction")
    #print(instruction)
    #print("index")
    #print(index)
    #print("index of current waypoint")
    #print(waypoints.index(instruction))

    stepsTraversed = traverseToWaypoint(instruction)
    print("stepsTraversed: ", stepsTraversed)
    distanceTravelled = distanceTravelled + stepsTraversed

print("Distance travelled: ", distanceTravelled)
