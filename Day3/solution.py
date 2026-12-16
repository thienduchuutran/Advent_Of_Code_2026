with open('input.txt', 'r') as file:
    # print(type(file.read()))
    forest = file.readlines()

    def part1(count):

        for i in range((len(forest))):
            for j in range(len(forest[i])):
                if forest[i][j] == '#':
                    d = len(forest) - j
                    for c in range(1, d):
                        if forest[i][j+c] == '#':
                            if i + c < len(forest) and forest[i+c][j] == '#':
                                if forest[i+c][j+c] == '#':
                                    count += 1
        print(count)
# part1(0)

def part2(count):
    sets = []
    for i in range((len(forest))):
        for j in range(len(forest[i])):
            if forest[i][j] == '#':
                sets.append([i, j])

    
    for i in range(len(sets)):
        for j in range(i + 1, len(sets)):
            dr, dc = sets[j][0] - sets[i][0], sets[j][1] - sets[i][1]
            if dc <= 0:
                continue
            if [sets[i][0] + dc, sets[i][1] - dr] in sets and [sets[j][0] + dc, sets[j][1] - dr] in sets:
                count += 1
    print(count)
    

part2(0)