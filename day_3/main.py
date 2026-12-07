with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()

grid = content.split(f'\n')

for r, row in enumerate(grid):
    grid[r] = list(row)

xs = {}
ys = {}

cords = []

for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] == '#':
            if j not in xs:
                xs[j] = [i]
            else:
                xs[j].append(i)

            if i not in ys:
                ys[i] = [j]
            else:
                ys[i].append(j)
            
            cords.append([j, i])

seen = set()
total = 0

for cord in cords:
    x = cord[0]
    y = cord[1]

    oys = xs[x]
    oxs = ys[y]
    
    for px in oxs:
        for py in oys:
            if abs(px - x) != abs(py - y) or px == x or py == y:
                continue
            key = (min(x, px), min(y, py), abs(px - x))
            if grid[py][px] == '#' and key not in seen:
                total += 1
                seen.add(key)
    
print(total)