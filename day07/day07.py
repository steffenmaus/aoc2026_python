with open('input.txt') as file:
    lines = [line.rstrip() for line in file]

open = []
coords = {}
ALL = set()
for l in lines:
    id = l.split()[0]
    ALL.add(id)
    if "is at" in l:
        a, b = l.split("is at ")[1].split(",")
        coords[id] = (int(a), int(b))
    elif "between" in l:
        a, b = l.split("between ")[1].split(" and ")
        open.append(("inline", a, id, b))
        ALL |= {a,b}
    elif "from" in l:
        a, b = l.split("is ")[1].split()[0].split(",")
        open.append(("offset", id, int(a), int(b), l.split()[-1]))
        ALL.add(l.split()[-1])

while open:
    next = []
    for instr in open:
        if instr[0] == "inline":
            _, a, b, c = instr
            if a in coords and b in coords:
                x1, y1 = coords[a]
                x2, y2 = coords[b]
                coords[c] = (x2 + (x2 - x1), y2 + (y2 - y1))
            elif a in coords and c in coords:
                x1, y1 = coords[a]
                x3, y3 = coords[c]
                coords[b] = ((x1 + x3) // 2, (y1 + y3) // 2)
            elif b in coords and c in coords:
                x2, y2 = coords[b]
                x3, y3 = coords[c]
                coords[a] = (x2 + (x2 - x3), y2 + (y2 - y3))
            else:
                next.append(instr)
        elif instr[0] == "offset":
            _, a, dx, dy, b = instr
            if b in coords:
                x, y = coords[b]
                coords[a] = (x + dx, y + dy)
            elif a in coords:
                x, y = coords[a]
                coords[b] = (x - dx, y - dy)
            else:
                next.append(instr)
    if len(next) == len(open):
        break
    open = next


p1 = ",".join([str(x) for x in coords["SHOVEL"]])
print("Part 1: " + str(p1))


from z3 import *
X = {}
Y = {}
my_solver = Solver()
for p in ALL:
    x = Real(p+"_x")
    y = Real(p+"_y")
    X[p] = x
    Y[p] = y

for c in coords:
    my_solver.add(X[c] == coords[c][0])
    my_solver.add(Y[c] == coords[c][1])

for instr in open:
    if instr[0] == "inline":
        _, a, b, c = instr
        my_solver.add(X[c] == X[b] + (X[b] - X[a]))
        my_solver.add(Y[c] == Y[b] + (Y[b] - Y[a]))
    elif instr[0] == "offset":
        _, a, dx, dy, b = instr
        my_solver.add(X[a] == X[b] + dx)
        my_solver.add(Y[a] == Y[b] + dy)

res = my_solver.check()
M = my_solver.model()

p2 = str(M.eval(X["X"])) + "," + str(M.eval(Y["X"]))

print("Part 2: " + str(p2))
