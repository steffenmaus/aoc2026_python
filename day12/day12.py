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
SIDES_INVERSE = {v: k for k, v in SIDES.items()}


def get_all_nei(p):
    x, y = p
    r = [(x, y + 1), (x, y - 1), (x + 1, y), (x - 1, y)]
    r = [p for p in r if 0 <= p[0] < X and 0 <= p[1] < X]
    return r


@functools.cache
def steps_in_mundane_room(room_id, side):
    distances = {}
    border = {SIDES[side]}
    steps = 1
    while border:
        next_border = set()
        for p in border:
            distances[p] = steps
            for n in get_all_nei(p):
                if n not in distances:
                    if rooms_mundane[room_id][n[1]][n[0]] == ".":
                        next_border.add(n)
        border = next_border
        steps += 1
    return {SIDES_INVERSE[k]: v for k, v in distances.items() if k in SIDES_INVERSE and k != SIDES[side]}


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


# assume: always middle exits
@functools.cache
def steps_in_recursive_room(room_id, side, depth):
    if depth == MAX_DEPTH:
        return steps_in_mundane_room(room_id, side)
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

        for nside, d in steps_in_recursive_room(rooms_recursive[room_id][y][x], cside, depth + 1).items():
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

p1 = steps_in_recursive_room("T", "L", 0)["R"] - 1

print("Part 1: " + str(p1))
