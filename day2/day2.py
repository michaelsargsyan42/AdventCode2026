def part_1(f, wordDistances):
    answer = 0
    for l in f:
        l = l.strip()
        start = 'r'
        for curr in l:
            answer += wordDistances[start + curr]
            start = curr

    return answer

def part_2(f, w):
    answer = 0
    for l in f:
        l = 'r'+l.strip()
        
        doneIndex = set()
        
        i = 0
        for _ in range(len(l)-1):
            max = -1
            maxIndex = -1
            doneIndex.add(i)
            for j in range(len(l)):
                if j in doneIndex: continue
                if i == j: continue

            
                if w[l[i] + l[j]] > max:
                    max = w[l[i] + l[j]]
                    maxIndex = j

                if max == 6: break

            
            i = maxIndex
            doneIndex.add(maxIndex)
        
            answer += max
    return answer
            
with open("input.txt") as f:
    wordDistances = {}
    wp = "roygbv"
    for i in range(len(wp)):
        for j in range(len(wp)):
            if i < j: wordDistances[wp[i]+wp[j]] = j-i
            else: wordDistances[wp[i]+wp[j]] = j+6 - i
    
    print(part_2(f, wordDistances))