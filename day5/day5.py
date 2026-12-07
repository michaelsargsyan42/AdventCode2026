def parse(command, num):
    if command[0] == '*': return num * int(command[1])
    if command[0] == '/': return num // int(command[1])
    if command == "oct": return int(oct(int(num))[2:])
    if command == "bksp": return 0 if num < 10 else num//10
    if len(command) == 1: 
        
        return int(command) if num == 0 else num * 10 + int(command)

    else:
        newNum = ''
        for i in str(num):
            if i == command[0]: newNum += command[3]
            else: newNum += i
        return int(newNum)

def part_1(commands):
    numbers = set()
    for i in commands:
        first_num = parse(i, 0)
        for j in commands:
            second_num = parse(j, first_num)
            for p in commands:
                third_num = second_num
                third_num = parse(p, third_num)
                numbers.add(third_num)

    return sum(numbers)

def part_2(commands):
    numbers = {0: False}
    while False in numbers.values():
        keysList = list(numbers.keys())
        for i in keysList:
            assumeTrue = True
            for command in commands:
                newNum = parse(command, i)
                if newNum > 9999: continue
                if newNum not in numbers:
                    numbers[newNum] = False
                    assumeTrue = False
            numbers[i] = assumeTrue
    return sum(numbers.keys()))

with open("input.txt") as f:
    for l in f:
        commands = l.split()
    commands = [c[1:len(c)-1] for c in commands]
    part_2(commands)