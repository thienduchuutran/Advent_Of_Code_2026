with open('input.txt', 'r') as file:
    # print(type(file.read()))
    program = file.read()

waypoints = list('roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv')
print(len(waypoints))
def part1(prorgam):
    res = 0
    distance  = 1
    i = 1

    for char in program:
        while char != waypoints[i]:
            if i + 1 == len(waypoints):
                i = (i+1) % len(waypoints)
            else:
                i += 1
            distance += 1

        res += distance
        distance = 0
        if i + 1 == len(waypoints):
            i = (i+1) % len(waypoints)
        else:
            i += 1
        distance += 1
    return res

def part2(program):
    hash_map_program = {}
    hash_map_waypoints = {'r': 6, 'v': 5, 'b': 4, 'g': 3, 'y': 2, 'o': 1}
    res = 0

    for char in program:
        if char not in hash_map_program:
            hash_map_program[char] = 1
        else:
            hash_map_program[char] += 1

    for waypoint, distance in hash_map_program.items():
        # print(distance, hash_map_waypoints[waypoint])
        res += (distance - 1) * 6 + 5



    return res

# print(part1(program))
print(part2(program))