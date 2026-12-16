from collections import deque

with open('input.txt') as file:
    lines = [line.rstrip() for line in file]


class UnionFind:
    def __init__(self, points):
        self.parent = {p: p for p in points}
        self.size = {p: 1 for p in points}

    def copy(self):
        copy = UnionFind(dict())
        copy.parent = self.parent.copy()
        copy.size = self.size.copy()
        return copy

    def find(self, p):
        parent = self.parent[p]
        if p == parent:
            return parent
        return self.find(parent)

    def union(self, p, q):
        p_root = self.find(p)
        q_root = self.find(q)
        if p_root == q_root:
            return False, self.size[p_root]
        if self.size[p_root] < self.size[q_root]:
            p_root, q_root = q_root, p_root

        self.parent[q_root] = p_root
        self.size[p_root] += self.size[q_root]
        return True, self.size[p_root]


DIRS = [(-1, 0), (1, 0), (0, 1), (0, -1)]

SHAPES = {}
SHAPES["|"] = {(0, 1), (0, -1)}
SHAPES["-"] = {(1, 0), (-1, 0)}
SHAPES["F"] = {(1, 0), (0, 1)}
SHAPES["7"] = {(-1, 0), (0, 1)}
SHAPES["L"] = {(1, 0), (0, -1)}
SHAPES["J"] = {(-1, 0), (0, -1)}

costs = {}
costs["|"] = 2
costs["-"] = 3
costs["F"] = 5
costs["7"] = 7
costs["L"] = 11
costs["J"] = 13

X = len(lines[0])
Y = len(lines)

open_points = set()
maze = {}
for y in range(Y):
    for x in range(X):
        p = (x, y)
        c = lines[y][x]
        if c != "#":
            maze[p] = c
            if c == ".":
                open_points.add(p)


def calc_costs(maze):
    total = 0
    for (x, y), c in maze.items():
        if c != ".":
            total += (1 + y + (1000 * x)) * costs[c]
    return total


def is_valid_neighbour(c, dn):
    if c == ".":
        return True
    return (-dn[0], -dn[1]) in SHAPES[c]


def is_mandatory_neighbour(c, dn):
    if c == ".":
        return False
    return (-dn[0], -dn[1]) in SHAPES[c]


def get_valid_neighbours(p, maze):
    x, y = p
    out = []
    for dx, dy in DIRS:
        n = (x + dx, y + dy)
        if n in maze:
            if is_valid_neighbour(maze[n], (dx, dy)):
                out.append((dx, dy))
    return out


def get_mandatory_neighbours(p, maze):
    x, y = p
    out = []
    for dx, dy in DIRS:
        n = (x + dx, y + dy)
        if n in maze:
            if is_mandatory_neighbour(maze[n], (dx, dy)):
                out.append((dx, dy))
    return out


def get_shape_by_neighbours(n1, n2):
    for s, dirs in SHAPES.items():
        if n1 in dirs and n2 in dirs:
            return s
    return None


def get_all_neighbour_points(p, maze):
    x, y = p
    out = []
    for dx, dy in DIRS:
        n = (x + dx, y + dy)
        if n in maze:
            out.append(n)
    return out


def deduce(maze, open_points, candidates):
    added = set()
    candidates = deque(candidates)
    while candidates:
        p = candidates.popleft()
        if p in open_points:
            mandatory_neighbours = get_mandatory_neighbours(p, maze)
            if len(mandatory_neighbours) > 2:
                return False, None
            if len(mandatory_neighbours) == 2:
                maze[p] = get_shape_by_neighbours(*mandatory_neighbours)
                added.add(p)
                open_points.remove(p)
                candidates.extend(get_all_neighbour_points(p, maze))
            else:
                valid_neighbours = get_valid_neighbours(p, maze)
                if len(valid_neighbours) < 2:
                    return False, None
                if len(valid_neighbours) == 2:
                    maze[p] = get_shape_by_neighbours(*valid_neighbours)
                    added.add(p)
                    open_points.remove(p)
                    candidates.extend(get_all_neighbour_points(p, maze))
    return True, added


def f(maze, open_traces, open_points, forced_point):
    candidates = []
    if forced_point:
        candidates.extend(get_all_neighbour_points(forced_point, maze))
    success, newly_added = deduce(maze, open_points, candidates)

    if not success:
        return None

    if forced_point:
        newly_added.add(forced_point)

    for p in newly_added:
        x, y = p
        for dx, dy in SHAPES[maze[p]]:
            n = (x + dx, y + dy)
            if n not in open_points:
                if n not in newly_added or n > p:
                    success, new_size = open_traces.union(p, n)
                    if not success:
                        if new_size == len(maze):
                            return maze
                        else:
                            return None

    p = min(open_points)
    mandatory_neighbours = get_mandatory_neighbours(p, maze)
    valid_neighbours = get_valid_neighbours(p, maze)

    assert len(mandatory_neighbours) == 1  # duo to min(open_points)
    mn = mandatory_neighbours[0]

    for vn in valid_neighbours:
        if mn != vn:
            next_maze = maze.copy()
            next_maze[p] = get_shape_by_neighbours(mn, vn)
            r = f(next_maze, open_traces.copy(), open_points - {p}, p)
            if r:
                return r
    return None


deduce(maze, open_points, open_points)
p1 = calc_costs(maze)

open_traces = UnionFind([p for p in maze])
for p in maze.keys() - open_points:
    x, y = p
    for dx, dy in SHAPES[maze[p]]:
        n = (x + dx, y + dy)
        if n not in open_points:
            open_traces.union(p, n)

p2 = calc_costs(f(maze, open_traces, open_points, None))

print("Part 1: " + str(p1))
print("Part 2: " + str(p2))
