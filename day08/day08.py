with open('input.txt') as file:
    lines = [line.rstrip() for line in file]

seed = lines[0].split()[1]
start = int(lines[1].split()[-1])
length = int(lines[2].split()[-1])

current = seed
N = 1
while len(current) < start + length:
    current += current[N - 1:N - 1 + N][::-1]
    N += 1
p1 = current[start - 1:start - 1 + length]

print("Part 1: " + str(p1))

N_starts = {}
start += 100000000000000
N = 1
size = len(seed)
while size < start + length:
    N_starts[N] = N - 1
    size += N
    N += 1
N -= 1

import sys

sys.setrecursionlimit(10 ** 8)


def f(pos, used_N, size):
    if pos < len(seed):
        return seed[pos]
    if size - used_N > pos:
        return f(pos, used_N - 1, size - used_N)
    rel_pos = used_N - (size - pos)
    return f(N_starts[used_N] + (used_N - rel_pos - 1), used_N - 1, size - used_N)


print("Part 2 approach takes some time...")
p2 = ""
for pos in range(start - 1, start - 1 + length):
    p2 += f(pos, N, size)

print("Part 2: " + str(p2))
