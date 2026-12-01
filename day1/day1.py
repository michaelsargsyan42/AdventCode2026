# part 1
count = {}

with open("input.txt") as f:
    for key in f:
        if key not in count:
            count[key] = 1
        else: count[key] = count[key] + 1

answer = list({int(key): value for key, value in sorted(count.items(), key=lambda item: item[1])})

print(answer[-1]*answer[-2]*answer[-3])

#part 2
print(answer[0]*answer[1]*answer[2])


