import math
def part_1(matrix):
    nxt = None
    for i in matrix:
        if len(matrix[i]) == 2: 
            nxt = i
            break
    stop = math.floor((math.sqrt(len(matrix.keys()))-1)//2)


    prev1 = None
    prev2 = None
    for _ in range(stop):
        sides = []
        for side in matrix[nxt]:
            if side != prev1 and side!= prev2: sides.append(side)
        prev1 = sides[0]
        prev2 = sides[1]

        for potentialNext in matrix[prev1]:
            if potentialNext in matrix[prev2] and potentialNext != nxt:
                nxt = potentialNext
                break
  
    return nxt
   

def part_2(matrix):
    nxt = 0
    for i in matrix:
            if len(matrix[i]) == 2: 
                nxt = i
                break

    side = math.floor(math.sqrt(len(matrix)))
    grid = [[nxt]]

    prev = None

    # one side
    for j in range(side-1):
        candidates = list(matrix[nxt])
        if prev is not None: candidates.remove(prev)
        prev = nxt
        if len(matrix[candidates[0]]) > len(matrix[candidates[1]]):
            nxt = candidates[1]
        else:
            nxt = candidates[0]
        grid[0].append(nxt)

    print(side)
    for i in range(1, side):
        
        grid.append([])
        for l in grid[i-1]:
            
            for p in matrix[l]:
                if p not in grid[i-1] and p not in grid[i]:
                    if i != 1:
                        if p in grid[i-2]: continue

                    
                    grid[i].append(p)

    a, b, c, d = 0,0,0,0
    for i in range(side):
        for j in range(side):
            if grid[i][j] == '1': a = (i,j)
            if grid[i][j] == '2': b = (i,j)
            if grid[i][j] == '3': c = (i,j)
            if grid[i][j] == '2026': d = (i,j)

    #diff = (abs(a[0]-d[0]), abs(a[1]-d[1]))
    diff = (abs(a[0]-d[0]), abs(a[1]-d[1]))
    print(diff)
    a_og = (47,30)
    candidates = [ (a_og[0]+diff[0], a_og[1]+diff[1] ), (a_og[0]+diff[0], a_og[1]-diff[1] ),(a_og[0]-diff[0], a_og[1]+diff[1] ), (a_og[0]-diff[0], a_og[1]-diff[1] )]

    diff = (abs(b[0]-d[0]), abs(b[1]-d[1]))
    print(diff)
    b_og = (29,59)
    candidates_b = [ (b_og[0]+diff[0], b_og[1]+diff[1] ), (b_og[0]+diff[0], b_og[1]-diff[1] ),(b_og[0]-diff[0], b_og[1]+diff[1] ), (b_og[0]-diff[0], b_og[1]-diff[1] )]

    diff = (abs(c[0]-d[0]), abs(c[1]-d[1]))
    print(diff)
    c_og = (56, 35)
    candidates_c = [ (c_og[0]+diff[0], c_og[1]+diff[1] ), (c_og[0]+diff[0], c_og[1]-diff[1] ),(c_og[0]-diff[0], c_og[1]+diff[1] ), (c_og[0]-diff[0], c_og[1]-diff[1] )]

    for i in candidates:
        if i in candidates_b and i in candidates_c: return i

with open("input.txt") as f:
    matrix = {}
    for l in f:
        all = l.strip().split('-')
        key = all[0]
        el = all[1].split(',')
        if key not in matrix:
            matrix[key] = set()
        for i in el:
            if i not in matrix: matrix[i] = set()
            matrix[key].add(i)
            matrix[i].add(key)

    print(str(part_2(matrix)))