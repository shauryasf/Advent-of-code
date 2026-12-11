from functools import lru_cache


def p1(data):
    env = {'acc' : 2026}
    for line in data.split('\n'):
        if 'if' in line:
            line += ' else acc'
        exec(line, env)
    return env['acc']


inf = 10**15
ninf = -10**15

def intersect(l, r, l2, r2):
    if l > l2:
        l, l2 = l2, l
        r, r2 = r2, r

    if r < l2:
        return None

    return l2, min(r, r2)

def disjoint_inter(l, r, l2, r2):
    if l > l2:
        l, l2 = l2, l
        r, r2 = r2, r
    ret = intersect(l, r, l2, r2)
    if not ret:
        return l, r, None, None, l2, r2

    l3, r3 = ret
    return l, l3 - 1, l3, r3, r3 + 1, max(r2, r)

    

def solve(data):
    ops = []
    for line in data.split('\n'):
        stuff = line.split()
        a, b, c = stuff[2], stuff[3], stuff[4]
        operands = [b]
        if b == '+':
            operands.append(int(c))
        else:
            operands.append(int(a))
        if len(stuff) == 9:
            o = stuff[-2]
            val = int(stuff[-1])
            operands.append(o)
            operands.append(val)
        ops.append(operands)
    n = len(ops)

    @lru_cache(maxsize = None)
    def find(l, r, hit, i):
        if i == n:
            if l <= 2026 <= r:
                return hit
            return 0
        res = 0
        o = ops[i]
        op, num = o[0], o[1]
        if len(o) == 2:
            if op == '+':
                res += find(l + num, r + num, hit, i + 1)
            else:
                res += find(num - r, num - l, hit, i + 1)
        else:
            comp, c = o[2], o[3]
            if comp == '<':
                ret = intersect(l, r, ninf, c - 1)
                ret2 = intersect(l, r, c, inf)
            else:
                ret = intersect(l, r, c + 1, inf)
                ret2 = intersect(l, r, ninf, c)

            if ret2:
                l3, r3 = ret2
            if ret:
                l2, r2 = ret
                if op == '+':
                    l2, r2 = l2 + num, r2 + num
                else:
                    l2, r2 = num - r2, num - l2
                if ret2:
                    l3, r3 = ret2

                    l2, r2, c, d, l3, r3 = disjoint_inter(l2, r2, l3, r3)
                    if c is not None:
                        res += find(c, d, hit + hit, i + 1)

                if l2 <= r2:
                    res += find(l2, r2, hit, i + 1)
                
            if ret2 and l3 <= r3:
                res += find(l3, r3, hit, i + 1)

        return res
    return p1(data), find(ninf, inf, 1, 0)