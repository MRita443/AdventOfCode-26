WAYPOINTS = "roygbv"

def count_distance(input: str):
    curr_index = 0
    total_dist = 0

    for dir in input:
        dist_from_start = WAYPOINTS.find(dir)
        dist = dist_from_start - curr_index

        if dist_from_start <= curr_index:
            total_dist += len(WAYPOINTS) - curr_index
            total_dist += dist_from_start
            curr_index = dist_from_start
        else:
            curr_index += dist
            total_dist += dist
    return total_dist

def rearrange_dirs(input: str):
    counts_dict = {}
    for dir in input:
        counts_dict[dir] = counts_dict.get(dir, 0) + 1
    curr_index = 0
    rearranged = WAYPOINTS[0]
    counts_dict[WAYPOINTS[0]] -= 1

    while len(rearranged) < len(input):
        curr_dir = rearranged[-1]
        curr_index = WAYPOINTS.find(curr_dir) + 1 # start from current letter for a full loop
        leftover_count = 0

        while leftover_count == 0:
            curr_index -= 1  # if current letter unavailable, move backwards to second furthest
            leftover_count = counts_dict.get(WAYPOINTS[curr_index], 0)

        rearranged += WAYPOINTS[curr_index]
        counts_dict[WAYPOINTS[curr_index]] -= 1
    return rearranged

with open('day2/input.txt') as f:
    input = f.readline()

print(count_distance(rearrange_dirs(input)))


    

