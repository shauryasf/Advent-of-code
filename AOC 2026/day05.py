def apply(curr, o):
    if o[0] == "*":
        return curr * int(o[1:])
    elif o[0] == "/":
        return curr // int(o[1:])
    elif o[0] == 'o':
        return int(oct(curr)[2:])
    elif o[0] == 'b':
        return curr // 10
    elif len(o) > 1:
        return int(str(curr).replace(o[0], o[-1]))
    return int(str(curr) + o[0])

def solve(data):
    elems = [o[1:-1] for o in data.split()]
    vis = set()
    bfs = [(0, 0)]
    p1picked = False
    p1 = 0 
    dump = 0
    for u, c in bfs:
        if c == 4 and not p1picked:
            p1picked = True
            p1 = sum(vis) - dump
        for op in elems:
            v = apply(u, op)
            if len(str(v)) > 4:
                continue
            if v not in vis:
                vis.add(v)
                if c == 3:
                    dump += v
                bfs.append((v, c + 1))
    p2 = sum(vis)
    return p1, p2