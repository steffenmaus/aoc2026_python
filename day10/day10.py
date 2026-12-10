import heapq

regions = [group.split("\n") for group in open("input.txt").read().strip().split("\n\n")]

DIRS = [(0, 1), (1, 0), (-1, 0), (0, -1)]


def bfs_distances(shelter, floor):
    steps = 0
    open = {shelter}
    out = {}
    while open:
        next = set()
        for r in open:
            out[r] = steps
            for d in DIRS:
                n = (r[0] + d[0], r[1] + d[1])
                if n in floor and n not in out:
                    next.add(n)
        open = next
        steps += 1
    return out


def get_heuristic(robots, distances):
    return max([distances[r] for r in robots])


def a_star(robots, floor, distances):
    done = set()
    tentative_g_score = {robots: 0}
    Q = [(0, robots)]
    while Q:
        dist, current = heapq.heappop(Q)

        if current in done:
            continue
        done.add(current)

        if get_heuristic(current, distances) == 0:
            return dist

        for d in DIRS:
            next = []
            for r in current:
                nr = (r[0] + d[0]), (r[1] + d[1])
                if nr in floor:
                    next.append(nr)
                else:
                    next.append(r)
            next = tuple(next)

            if next not in done:
                next_tentative = tentative_g_score[current] + 1
                if next_tentative < tentative_g_score.get(next, float("inf")):
                    tentative_g_score[next] = next_tentative
                    heapq.heappush(Q, (next_tentative + get_heuristic(next, distances), next))
    return 0


def f(region):
    floor = set()
    robots = set()
    shelters = set()
    for x in range(len(region[0])):
        for y in range(len(region)):
            p = (x, y)
            match region[y][x]:
                case "@":
                    floor.add(p)
                    robots.add(p)
                case ".":
                    floor.add(p)
                case "S":
                    floor.add(p)
                    shelters.add(p)
    distances = {}
    for s in shelters:
        distances |= bfs_distances(s, floor)
    r1 = sum([distances[r] for r in robots])
    r2 = a_star(tuple(robots), floor, distances)
    return r1, r2


p1 = 1
p2 = 1
for region in regions:
    res = f(region)
    p1 *= res[0]
    p2 *= res[1]

print("Part 1: " + str(p1))
print("Part 2: " + str(p2))
