from z3 import *
def solve(data):
    coords = []
    froms = []
    betweens = []
    pos = {}
    for line in data.split('\n'):
        l = line.split()
        if 'at' in line:
            x, y = map(int, l[-1].split(','))
            a = l[0]
            coords.append((a, x, y))
            px, py = Reals(a + 'x ' + a + 'y')
            if a not in pos:
                pos[a] = (px, py)
        elif 'from' in line:
            a = l[0]
            b = l[-1]
            dx, dy = map(int, l[2].split(','))
            froms.append((a, dx, dy, b))
            px, py = Reals(a + 'x ' + a + 'y')
            if a not in pos:
                pos[a] = (px, py)
            px2, py2 = Reals(b + 'x ' + b + 'y')
            if b not in pos:
                pos[b] = (px2, py2)
        else:
            a = l[0]
            b = l[-3]
            c = l[-1]
            betweens.append((a, b, c))
            px, py = Reals(a + 'x ' + a + 'y')
            if a not in pos:
                pos[a] = (px, py)
            px2, py2 = Reals(b + 'x ' + b + 'y')
            if b not in pos:
                pos[b] = (px2, py2)
            px3, py3 = Reals(c + 'x ' + c + 'y')
            if c not in pos:
                pos[c] = (px3, py3)

    s = Solver()
    for a, x, y in coords:
        px, py = pos[a]
        s.add(px == x)
        s.add(py == y)

    for a, dx, dy, b in froms:
        px, py = pos[a]
        px2, py2 = pos[b]
        s.add(px == px2 + dx)
        s.add(py == py2 + dy)
        s.add(px2 == px - dx)
        s.add(py2 == py - dy)

    for a, b, c in betweens:
        px, py = pos[a]
        px2, py2 = pos[b]
        px3, py3 = pos[c]
        s.add(2 * px == px2 + px3)
        s.add(2 * py == py2 + py3)

    if s.check() == sat:
        m = s.model()
        ax, ay = pos['SHOVEL']
        px, py = pos['X']

        return (m.eval(ax), m.eval(ay)), (m.eval(px), m.eval(py))