def check(og, code):
        for i in range(len(og)):
            if og[i] != code[i] and og[i] != '?': return False
        return True

def minimum(l):
    substrings = ['']
    colors = 'roygbv'
    for i in range(len(l)):
        print(substrings)
        if l[i] != '?':
            substrings = [base + l[i] for base in substrings]
        else:
            substrings = [base + j for j in colors for base in substrings]

        for base in substrings:
            code = base * (len(l))
            if check(l, code):
                return len(base)

def part_1(f):
    sum = 0
    barcodes = {}
    for l in f:
        l = l.strip()
        print("----")
        print(l)
        if l not in barcodes:
            answer = minimum(l)
            sum += answer
            barcodes[l] = answer
            print("answer is " + str(answer))
        else: sum += barcodes[l]
    return sum

def partial_equality(s, base):
    for i in range(len(s)):
        if s[i] == '?': continue
        else:
            if s[i] == base[i%(len(base))]: continue
            if base[i%(len(base))] == '?':
                base = base[:i%(len(base))] + s[i] + base[i%(len(base))+1:]
            else:
                return False
    return True
    
        

def part_2(f):
    text = ""
    for l in f:
        text += l.strip()
    base = text[0]
    for i in range(1,len(text)-1):
        base = base + text[i]
        if partial_equality(text, base): 
            return len(base)

with open("input.txt") as f:
    print(part_2(f))