directions = {
    'J':((-1, 0), (0, -1)),
    'L':((-1, 0), (0, 1)),
    '7':((1, 0), (0, -1)),
    'F':((1, 0), (0, 1)),
    '|':((-1, 0), (1, 0)),
    '-':((0, -1), (0, 1))
}

okh = {
    '--',
    'F7',
    'LJ',
    'FJ',
    'L7',
    'L-',
    'F-',
    '-7',
    '-J',
    '||',
    'J|',
    '7|',
    '|F',
    '|L',
    '7F',
    'JL',
    'JF',
    '7L'
}

okv = {
    '||',
    'FL',
    'FJ',
    '7J',
    '7L',
    '|L',
    '|J',
    'F|',
    '7|',
    '--',
    '-7',
    '-F',
    'J-',
    'L-',
    'LF',
    'L7',
    'JF',
    'J7'
}


options = {'-' : 3, '|' : 2, 'L' : 11, 'J' : 13, '7' : 7, 'F' : 5}

def ok(x, y, grid, n, m):
    return (0 <= x < n) and (0 <= y < m) and grid[x][y] != '#'

def check(grid, i, j, n, m):
    maybe = []
    for c in options:
        lx, ly = i, j - 1
        f = True
        if ok(lx, ly, grid, n, m):
            if grid[lx][ly] != '.':
                s = grid[lx][ly] + c
                if s not in okh:
                    f = False
        elif c in '-J7':
            f = False
        rx, ry = i, j + 1
        if ok(rx, ry, grid, n, m):
            if grid[rx][ry] != '.':
                s = c + grid[rx][ry]
                if s not in okh:
                    f = False
        elif c in '-FL':
            f = False
        
        ux, uy = i - 1, j
        if ok(ux, uy, grid, n, m):
            if grid[ux][uy] != '.':
                s = grid[ux][uy] + c
                if s not in okv:
                    f = False
        elif c in '|LJ':
            f = False
        dx, dy = i + 1, j
        if ok(dx, dy, grid, n, m):
            if grid[dx][dy] != '.':
                s = c + grid[dx][dy]
                if s not in okv:
                    f = False
        elif c in '|F7':
            f = False
        if f:
            maybe.append(c)

    return maybe

class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.comp = n
        self.stack1 = []
        self.stack2 = []

    def find(self, a):
        acopy = a
        while self.parent[a] != a:
            a = self.parent[a]

        return a

    def union(self, a, b):
        pa, pb = self.find(a), self.find(b)
        if pa != pb:
            if self.size[pa] < self.size[pb]:
                pa, pb = pb, pa
            self.size[pa] += self.size[pb]
            self.comp -= 1
            self.parent[pb] = pa
            self.stack1.append(pb)
            self.stack2.append(pa)

    def rollback(self):
        pb = self.stack1.pop()
        self.parent[pb] = pb
        pa = self.stack2.pop()
        self.size[pa] -= self.size[pb]
        self.comp += 1

def p1(data):
    grid = [list(row) for row in data.split('\n')]
    n = len(grid)
    m = len(grid[0])
    change = -1
    while change:
        change = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == '.':
                    maybe = check(grid, i, j, n, m)
                    if len(maybe) == 1:
                        grid[i][j] = maybe.pop()
                        change += 1

    return score(grid, n, m), grid, n, m

def node(i, j, m):
    return m * i + j

def score(grid, n, m):
    res = 0
    for i in range(n):
        for j in range(m):
            c = grid[i][j]
            if c in options:
                base = options[c]
                factor = 1 + i + 1000 * j
                res += base * factor
    return res

def solve(data):
    part1, grid, n, m = p1(data)
    traces = sum(row.count('.') for row in grid)
    tot = n * m
    dsu = DSU(tot)
    for i in range(n):
        for j in range(m):
            if grid[i][j] in directions:
                u = node(i, j, m)
                for dx, dy in directions[grid[i][j]]:
                    nx, ny = i + dx, j + dy
                    v = node(nx, ny, m)
                    dsu.union(u, v)
    obs = sum(row.count('#') for row in grid)
    def fill(i, j, t):
        global res
        if not t:
            if dsu.comp == obs + 1:
                # print('\n'.join(''.join(row) for row in grid))
                res = list(''.join(row) for row in grid)
            return
        if j < m - 1:
            ni, nj = i, j + 1
        else:
            ni, nj = i + 1, 0

        if grid[i][j] == '.':
            possible = check(grid, i, j, n, m)
            for choice in possible:
                grid[i][j] = choice
                u = node(i, j, m)
                merges = 0
                valid = True
                for dx, dy in directions[choice]:
                    nx, ny = i + dx, j + dy
                    if grid[nx][ny] != '.':
                        continue
                    v = node(nx, ny, m)

                    if dsu.find(u) != dsu.find(v):
                        dsu.union(u, v)
                        merges += 1
                    elif dsu.comp > obs + 1:
                        valid = False

                if valid:
                    fill(ni, nj, t - 1)
                while merges:
                    dsu.rollback()
                    merges -= 1

                grid[i][j] = '.'
        else:
            fill(ni, nj, t)

    fill(0, 0, traces)

    part2 = score(res, n, m)
    return part1, part2