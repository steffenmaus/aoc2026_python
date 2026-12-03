with open('input.txt') as file:
    lines = [line.rstrip() for line in file]

X = len(lines[0])
Y = len(lines)

p1 = 0
p2 = 0

trees = set()

for y in range(Y):
    for x in range(X):
        if lines[y][x] == '#':
            trees.add((x, y))

for t1 in trees:
    for t2 in trees:
        if t1 > t2:
            x1, y1 = t1
            x2, y2 = t2

            dx = x2 - x1
            dy = y2 - y1

            if dx == dy:
                if (x1, y2) in trees and (x2, y1) in trees:
                    p1 += 1

            x3 = x2 - dy
            y3 = y2 + dx

            x4 = x3 - dx
            y4 = y3 - dy
            if (x3, y3) in trees and (x4, y4) in trees:
                p2 += 1

p2 //= 2
print("Part 1: " + str(p1))
print("Part 2: " + str(p2))
