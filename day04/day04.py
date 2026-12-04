with open('input.txt') as file:
    lines = [line.rstrip() for line in file]


def val(chunks):
    for i in range(len(chunks[0])):
        C = {'?'}
        for chunk in chunks:
            if i in range(len(chunk)):
                C.add(chunk[i])
        if len(C) > 2:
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
