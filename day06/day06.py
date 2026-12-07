from collections import defaultdict

with open('input.txt') as file:
    lines = [line.rstrip() for line in file]


def calc_distances(start):
    out = {}
    border = set()
    border.add(start)
    completed = set()
    steps = 0
    while border:
        next_border = set()
        completed.update(border)
        for p in border:
            out[p] = steps
            for n in connected[p]:
                if n not in completed:
                    next_border.add(n)
        border = next_border
        steps += 1
    return out


def get_all_manhattan_points(p, d):
    x, y = p
    out = set()
    for dy in range(-d, d + 1):
        for dx in ((d - abs(dy)), -(d - abs(dy))):
            out.add((x + dx, y + dy))
    return out


connected = defaultdict(list)

for l in lines:
    a, other = l.split("-")
    for o in other.split(","):
        connected[a].append(o)
        connected[o].append(a)

corners = [p for p in connected if len(connected[p]) == 2]

distances = {}
for p in connected:
    distances[p] = calc_distances(p)

for k, v in distances.items():
    if len(set([v[c] for c in corners])) == 1:
        p1 = k

print("Part 1: " + str(p1))

coords = {}
coords["1"] = (47, 30)
coords["2"] = (29, 59)
coords["3"] = (56, 35)


# shortcut solution: required point needs to match this 3 criteria
# unfortunately there are still multiple (4 for my input) possible solutions
# however, a lot of points are already stable to calculate
# use those additional points to calc the desired 2026
def calc(p, a, b, c):
    candidates = (get_all_manhattan_points(coords[a], distances[p][a])
                  & get_all_manhattan_points(coords[b], distances[p][b])
                  & get_all_manhattan_points(coords[c], distances[p][c]))
    if len(candidates) == 1:
        coords[p] = candidates.pop()
        return coords[p]
    else:
        return None


def f():
    for p in connected.keys() - coords:
        calc(p, "1", "2", "3")

    for a in coords:
        for b in coords:
            for c in coords:
                if len({a, b, c}) == 3:
                    if calc("2026", a, b, c):
                        return coords["2026"]


p2 = ",".join([str(x) for x in f()])

print("Part 2: " + str(p2))
