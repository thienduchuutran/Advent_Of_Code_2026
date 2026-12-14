def read_input():
    with open("input.txt", "r", encoding="utf-8") as file:
        content = list(file.read())
        str = ''
        list_of_ids = []
        for char in content:
            if char == "\n":
                list_of_ids.append(int(str))
                str = ''
            else:
                str += char
    return list_of_ids
def part1(list_of_ids = []):
    hash_map = {}
    for id in list_of_ids:
        if id in hash_map:
            hash_map[id] += 1
        else:
            hash_map[id] = 1
    hash_map = dict(sorted(hash_map.items(), key=lambda item: item[1], reverse=True))
    result = 1
    for i in range(3):
        result *= list(hash_map.keys())[i]
    return [result, hash_map]

def part2(list_of_ids = []):
    result = 1
    for i in range(len(list_of_ids) -1, len(list_of_ids) - 4, -1):
        result *= list(list_of_ids.keys())[i]
    print(result)



list_of_ids = read_input()
print(part1(list_of_ids)[0])
part2(part1(list_of_ids)[1])
