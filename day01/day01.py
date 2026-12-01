from collections import defaultdict

with open('input.txt') as file:
    lines = [line.rstrip() for line in file]

counters = defaultdict(int)
for l in lines:
    counters[int(l)] += 1

sorted_counters = sorted(counters.items(), key=lambda c: c[1])

p1 = 1
p2 = 1

for v, k in sorted_counters[-3:]:
    p1 *= v

for v, k in sorted_counters[:3]:
    p2 *= v

print("Part 1: " + str(p1))
print("Part 2: " + str(p2))
