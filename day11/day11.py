import math

with open('input.txt') as file:
    lines = [line.rstrip() for line in file]


def intersection(range_a, range_b):
    a, b = sorted((range_a, range_b))
    if a[1] <= b[0]:
        return (0, 0)
    return (max(a[0], b[0]), min(a[1], b[1]))


def merge(ranges):
    ranges = sorted(ranges)
    if len(ranges) < 2:
        return ranges
    out = []
    prev = ranges[0]
    for current in ranges[1:]:
        if prev[1] >= current[0]:
            prev = (prev[0], current[1])
        else:
            out.append(prev)
            prev = current
    out.append(prev)
    return out


acc = 2026
for l in lines:
    if "if" in l:
        expr, cond = l.split("if")
        if eval(cond):
            exec(expr)
    else:
        exec(l)
p1 = acc

req = {(2026, 2027)} # all ranges [a,b)
for l in reversed(lines):
    spl = l.split()
    next_req = set()

    true_range = (-math.inf, math.inf)
    if "if" in l:
        if "<" in l:
            true_range = (-math.inf, int(spl[-1]))
            false_range = (int(spl[-1]), math.inf)
        else:
            true_range = (int(spl[-1]) + 1, math.inf)
            false_range = (-math.inf, int(spl[-1]) + 1)
        for r in req:
            next_req.add(intersection(r, false_range))

    for r1, r2 in req:
        if "- acc" in l:
            nr2 = (int(spl[2]) - r1) + 1  # [sic] nr1 nr2 swap
            nr1 = (int(spl[2]) - r2) + 1
            next_req.add(intersection(true_range, (nr1, nr2)))
        else:
            nr1 = r1 - int(spl[4])
            nr2 = r2 - int(spl[4])
            next_req.add(intersection(true_range, (nr1, nr2)))

    req = merge(next_req - {(0, 0)})

p2 = sum(r[1] - r[0] for r in req)

print("Part 1: " + str(p1))
print("Part 2: " + str(p2))
