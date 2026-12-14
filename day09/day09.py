with open('input.txt') as file:
    lines = [line.rstrip() for line in file]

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

obstructions = set()
maze = {}
for y in range(Y):
    for x in range(X):
        p = (x, y)
        c = lines[y][x]
        maze[p] = c
        match c:
            case "#":
                obstructions.add(p)


def calc_costs(maze):
    total = 0
    for (x, y), c in maze.items():
        if c not in "#.":
            total += (1 + y + (1000 * x)) * costs[c]
    return total


def is_valid_neighbour(c, dn):
    if c == ".":
        return True
    elif c == "#":
        return False
    return (-dn[0], -dn[1]) in SHAPES[c]


def is_mandatory_neighbour(c, dn):
    if c in "#.":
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


def deduce(maze):
    proceed = True
    while proceed:
        proceed = False
        for p, c in maze.items():
            if c == ".":
                mandatory_neighbours = get_mandatory_neighbours(p, maze)
                if len(mandatory_neighbours) > 2:
                    return None
                if len(mandatory_neighbours) == 2:
                    maze[p] = get_shape_by_neighbours(*mandatory_neighbours)
                    proceed = True
                else:
                    valid_neighbours = get_valid_neighbours(p, maze)
                    if len(valid_neighbours) < 2:
                        return None
                    if len(valid_neighbours) == 2:
                        maze[p] = get_shape_by_neighbours(*valid_neighbours)
                        proceed = True
    return maze


def is_maze_completed(maze):
    return all(c != "." for c in maze.values())


def check_for_single_loop(maze):
    p = (0, 0)
    done = set()
    open = {p}
    while open:
        done |= open
        next = set()
        for p in open:
            x, y = p
            for dx, dy in SHAPES[maze[p]]:
                n = (x + dx, y + dy)
                if n not in done:
                    next.add(n)
        open = next
    return len(done) == X * Y - len(obstructions)


def find_any_cycle(maze):
    done = set()
    for p, c in maze.items():
        if c not in "#." and p not in done:
            open = {p}
            while open:
                done |= open
                next = set()
                for p in open:
                    x, y = p
                    N = [(x + dx, y + dy) for dx, dy in SHAPES[maze[p]]]
                    if all(n in done for n in N):
                        return True
                    for n in N:
                        if n not in done and maze[n] != ".":
                            next.add(n)
                open = next
    return False


def f(maze):
    maze = deduce(maze)
    if maze is None:
        return None

    if is_maze_completed(maze):
        if check_for_single_loop(maze):
            return maze
        else:
            return None

    # costs about 99% of processing time
    # either find a faster approach for finding circles, or find an approach for discarding mazes even earlier.
    if find_any_cycle(maze):
        return None

    # ordering is currently top to bottom, left to right (initial filling of the maze).
    # ordering also has impact on execution time.
    # e.g. processing clusters in total before going to the next cluster nearly halved the time (for my input).
    # on other inputs this impact may vary or be negative.
    # to keep it simple, this approach was removed again.
    for p, c in maze.items():
        if c == ".":
            mandatory_neighbours = get_mandatory_neighbours(p, maze)
            valid_neighbours = get_valid_neighbours(p, maze)
            if len(mandatory_neighbours) == 1:
                mn = mandatory_neighbours[0]
                for vn in valid_neighbours:
                    if mn != vn:
                        shape = get_shape_by_neighbours(mn, vn)
                        next_maze = maze.copy()
                        next_maze[p] = shape
                        r = f(next_maze)
                        if r:
                            return r
            else:
                assert False  # can not happen in current processing order
            return None
    assert False


p1 = calc_costs(deduce(maze))
print("Part 1: " + str(p1))

print("Part 2 approach takes some time...")
p2 = calc_costs(f(maze))
print("Part 2: " + str(p2))
