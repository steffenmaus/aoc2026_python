from collections import defaultdict

with open('input.txt') as file:
    lines = [line.rstrip() for line in file]


def get_r90(grid):
    new_grid = {}
    for y in range(Y):
        for x in range(X):
            v = grid[(x, y)]
            nx = 40 - y
            ny = x
            new_grid[(nx, ny)] = v
    return new_grid


def get_flipped(grid):
    new_grid = {}
    for y in range(Y):
        for x in range(X):
            v = grid[(x, y)]
            ny = 40 - y
            new_grid[(x, ny)] = v
    return new_grid


def get_all_orientations(grid):
    g = grid
    for _ in range(4):
        g = get_r90(g)
        yield g
        g = get_flipped(g)
        yield g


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

# there are 8 possible orientations of the grid.
# with the correct orientation, there can still be a shift on both axis.
# however a valid orientation results in the same axis shift for all points.
# so we can choose an arbitrary initial orientation to start with.

# tl,tr,bl,br: topleft, topright, bottomleft, bottomright

# grid looks like:
# tl -- tr
# |      |
# |      |
# bl -- br

X, Y = 41, 41
grid = {}

tl = corners[0]
tr, bl = [c for c in corners if distances[tl][c] == 40]
br = [c for c in corners if distances[tl][c] == 80][0]

grid[(0, 0)] = tl
grid[(40, 0)] = tr
grid[(0, 40)] = bl
grid[(40, 40)] = br

# build top row
for dx in range(1, 40):
    grid[(dx, 0)] = (
            {x[0] for x in distances[tl].items() if x[1] == dx}
            & {x[0] for x in distances[tr].items() if x[1] == 40 - dx}).pop()

# build bottom row
for dx in range(1, 40):
    grid[(dx, 40)] = (
            {x[0] for x in distances[bl].items() if x[1] == dx}
            & {x[0] for x in distances[br].items() if x[1] == 40 - dx}).pop()

# build cols left to right
for x in range(X):
    top = grid[(x, 0)]
    bottom = grid[(x, 40)]
    for dy in range(1, 40):
        grid[(x, dy)] = (
                {p[0] for p in distances[top].items() if p[1] == dy}
                & {p[0] for p in distances[bottom].items() if p[1] == 40 - dy}).pop()


def calc_orientation_offset(coords):
    offsets = set()
    offsets.add((47 - coords["1"][0], 30 - coords["1"][1]))
    offsets.add((29 - coords["2"][0], 59 - coords["2"][1]))
    offsets.add((56 - coords["3"][0], 35 - coords["3"][1]))
    if len(offsets) == 1:
        return offsets.pop()
    else:
        return None


# check all 8 possible orientations, until you find the matching one (
for candidate in get_all_orientations(grid):
    coords = {}
    for y in range(Y):
        for x in range(X):
            coords[candidate[(x, y)]] = (x, y)
    offset = calc_orientation_offset(coords)
    if offset:
        p2 = str(coords["2026"][0] + offset[0]) + "," + str(coords["2026"][1] + offset[1])
        break

print("Part 1: " + str(p1))
print("Part 2: " + str(p2))
