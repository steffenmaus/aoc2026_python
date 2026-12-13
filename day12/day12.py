import functools
import heapq

rooms = [group.split("\n\n") for group in open("input.txt").read().strip().split("\n\n\n")]

rooms_recursive = {}
rooms_mundane = {}

X = None

for room in rooms:
    id = room[0][6]
    rooms_recursive[id] = room[1].split("\n")
    rooms_mundane[id] = room[2].split("\n")
    X = len(room[1].split("\n"))

SIDES = {}
SIDES["L"] = (0, X // 2)
SIDES["R"] = (X - 1, X // 2)
SIDES["T"] = (X // 2, 0)
SIDES["B"] = (X // 2, X - 1)


@functools.cache
def turned_neighbour(node):
    x, y, side = node
    match side:
        case "L":
            if x > 0:
                return (x - 1, y, "R")
        case "R":
            if x < X - 1:
                return (x + 1, y, "L")
        case "T":
            if y > 0:
                return (x, y - 1, "B")
        case "B":
            if y < X - 1:
                return (x, y + 1, "T")
    return None


@functools.cache
def f(room_id, side, depth):
    distances = {}
    Q = [(0, (SIDES[side][0], SIDES[side][1], side))]
    while Q:
        dist, current = heapq.heappop(Q)
        x, y, cside = current

        if current in distances:
            continue
        distances[current] = dist

        tn = turned_neighbour(current)
        if tn and tn not in distances:
            heapq.heappush(Q, (dist, tn))  # just turn around

        neighbours = {}
        if depth == MAX_DEPTH:
            if rooms_mundane[room_id][y][x] == ".":
                neighbours = {nside: 1 for nside in SIDES.keys() - {cside}}
        else:
            neighbours = f(rooms_recursive[room_id][y][x], cside, depth + 1)

        for nside, d in neighbours.items():
            n = (x, y, nside)
            if n not in distances:
                heapq.heappush(Q, (dist + d, n))

    out = {}
    for sc, sv in SIDES.items():
        k = (sv[0], sv[1], sc)
        if k in distances:
            out[sc] = distances[k]
    return out


MAX_DEPTH = 9

p1 = f("T", "L", 0)["R"] - 1

print("Part 1: " + str(p1))
