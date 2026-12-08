big = int(1e14)
eps = 1e-9
def solve(data):
    stuff = []
    for line in data.split('\n'):
        *_, s = line.split()
        stuff.append(s)
    seed = stuff[0]
    offset = int(stuff[1])
    length = int(stuff[2])
    l = len(seed)
    def find(pos):
        while pos >= l:
            num = ((1 + 8 * (pos + 1 - l))**0.5 - 1)
            if abs(num - int(num)) < eps:
                s = int(num//2)
            else:
                s = int(num//2 + 1)
            pos = 2 * s + l + s * (s - 1)//2 - pos - 2
        return seed[pos]
    p1 =  ''.join(find(offset - 1 + i) for i in range(length))
    p2 =  ''.join(find(offset + big - 1 + i) for i in range(length))
    return p1, p2