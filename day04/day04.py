with open('input.txt') as file:
    lines = [line.rstrip() for line in file]


def val(chunks):
    L = len(chunks[0])
    for chars in zip(*[chunk.ljust(L,'?') for chunk in chunks]):
        if len(set(chars) -{'?'}) > 1:
            return False
    return True


def f(code):
    for size in range(1, len(code) + 1):
        chunks = [code[i:i + size] for i in range(0, len(code), size)]
        if val(chunks):
            return size


p1 = 0
for l in lines:
    p1 += f(l)
p2 = f("".join(lines))

print("Part 1: " + str(p1))
print("Part 2: " + str(p2))
