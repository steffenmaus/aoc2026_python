with open('input.txt') as file:
    lines = [line.rstrip() for line in file]


def f(instr):
    waypoints = "roygbv"
    p = 0
    for current in instr:
        p += 1
        while waypoints[p % 6] != current:
            p += 1
    return p


p1 = f(lines[0])
p2 = f(sorted(lines[0], key=lambda c: "rvbgyo".index(c)))

print("Part 1: " + str(p1))
print("Part 2: " + str(p2))
