WAYPOINTS = "roygbv"

with open('day2/input5.txt') as f:
    input = f.readline()

curr_waypoints = WAYPOINTS
curr_index = 0
total_dist = 0

for dir in input:
    dist_from_start = curr_waypoints.find(dir)
    dist = dist_from_start - curr_index

    if dist_from_start <= curr_index:
        total_dist += len(WAYPOINTS) - curr_index
        total_dist += dist_from_start
        curr_index = dist_from_start
    else:
        curr_index += dist
        total_dist += dist

print(total_dist)


    

