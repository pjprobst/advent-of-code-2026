with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()

count = {
    'r':0,
    'o':0,
    'y':0,
    'g':0,
    'b':0,
    'v':0
}

for inst in content:
    count[inst] += 1

i = 0
pattern = "r,o,y,g,b,v".split(',')

total = 0

for _ in range(len(content)):
    print('curr:', pattern[i])
    for j in range(len(pattern)):
        if count[pattern[i-j]] != 0:
            print('to:', pattern[i-j])
            total += 6 - j
            count[pattern[i-j]] -= 1
            i = i-j if i-j >= 0 else 6 + i-j
            break

print(total)