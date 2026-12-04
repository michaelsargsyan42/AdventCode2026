def part_1_2(f):
    treeSet = set()
    i = 0
    for l in f:
        for j in range(len(l)):
            if l[j] == '#': treeSet.add((i, j))
        i += 1
    treeSet = sorted(treeSet)
    count = 0
    for i in range(len(treeSet)-1):
        for j in range(i+1, len(treeSet)):
            if treeSet[i][1] == treeSet[j][1]: continue
            side1 = treeSet[j][1] - treeSet[i][1]
            side0 = treeSet[j][0] - treeSet[i][0]

            if side1 < 0 or side0 < 0: continue

            if (treeSet[i][0] + side1, treeSet[i][1]-side0) in treeSet and  (treeSet[j][0] + side1, treeSet[j][1] - side0) in treeSet: count += 1        
    return count

with open("input.txt") as f:
    print(part_1_2(f))

