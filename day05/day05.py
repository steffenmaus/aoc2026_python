import sys

sys.setrecursionlimit(10 ** 6)

with open('input.txt') as file:
    lines = [line.rstrip() for line in file]


def f(instr, current):
    if instr.isnumeric():
        next = int(str(current) + instr)
    elif instr.startswith("*"):
        next = current * int(instr[1:])
    elif instr.startswith("/"):
        next = current // int(instr[1:])
    elif "->" in instr:
        a, b = instr.split("->")
        next = int(str(current).replace(a,b))
    elif instr == "oct":
        next = int(oct(current)[2:])
    elif instr == "bksp":
        next = current // 10

    if next > 9999:
        return current
    return next


def deep(current):
    for instr in INSTR:
        next = f(instr, current)
        if next not in reachable:
            reachable.add(next)
            deep(next)


INSTR = set()
for button in lines[0].split():
    INSTR.add(button[1:-1])

reachable = {0}
for i1 in INSTR:
    for i2 in INSTR:
        for i3 in INSTR:
            r1 = f(i1, 0)
            r2 = f(i2, r1)
            r3 = f(i3, r2)
            reachable |= {r1, r2, r3}
p1 = sum(reachable)

reachable = {0}
deep(0)
p2 = sum(reachable)

print("Part 1: " + str(p1))
print("Part 2: " + str(p2))
