from collections import defaultdict, Counter
from itertools import permutations
from math import isqrt

move = [(0, 1), (-1, 0), (1, 0), (0, -1)]

def find(a, b):
    x, y = a
    x2, y2 = b
    yield from [(x, y2), (x2, y)]

def part1(data):
    edges = []
    for line in data.split('\n'):
        a, b = line.split('-')
        a = int(a)
        for elem in map(int, b.split(',')):
            edges.append((a, elem))
    graph = defaultdict(set)
    deg = Counter()
    for u, v in edges:
        graph[u].add(v)
        graph[v].add(u)
        deg[u] += 1
        deg[v] += 1
    bfs = []
    dist = defaultdict(lambda : -1)
    for node, d in deg.items():
        if d == 2:
            bfs.append(node)
            dist[node] = 0

    for u in bfs:
        for v in graph[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                bfs.append(v)

    l = isqrt(len(graph)) - 1
    for node in graph:
        if deg[node] == 4 and dist[node] == l:
            return node, graph
        
def explore(graph, moves):
    n = isqrt(len(graph))
    centre = (n//2, n//2)
    x, y = centre
    centid = 1360
    bfs = []
    mapper = {centid : centre}
    seen = {centre}
    where = {}
    neighs = list(graph[centid])
    for i, (dx, dy) in enumerate(moves):
        nx, ny = x + dx, y + dy
        where[(nx, ny)] = (dx, dy)
        bfs.append(neighs[i])
        seen.add((nx, ny))
        mapper[neighs[i]] = (nx, ny)
    for elem in bfs:
        for elem2 in bfs:
            if elem != elem2:
                x, y = mapper[elem]
                x2, y2 = mapper[elem2]
                if (x == x2 or y == y2) and len(graph[elem] & graph[elem2]) > 1:
                    return None
    while bfs:
        neigh = {}
        for u in bfs:
            s = set()
            for v in graph[u]:
                if v not in mapper:
                    s.add(v)
            neigh[u] = s
        bfs2 = []
        for i, u in enumerate(bfs):
            interest = []
            c = neigh[u]
            for j, v in enumerate(bfs):
                if i != j and c & neigh[v]:
                    interest.append(v)
            for node in interest:
                s2 = c & neigh[node]
                go = s2.pop()
                if go not in mapper:
                    pos = [(x, y) for x, y in find(mapper[u], mapper[node]) if (x, y) not in seen]
                    pos = pos[0]
                    mapper[go] = pos
                    seen.add(pos)
                    bfs2.append(go)
            for node in c:
                if node not in mapper:
                    x, y = mapper[u]
                    dx, dy = where[(x, y)]
                    nx, ny = x + dx, y + dy
                    mapper[node] = (nx, ny)
                    seen.add((nx, ny))
                    where[(nx, ny)] = (dx, dy)
                    bfs2.append(node)
        bfs = bfs2
    return mapper[1], mapper[2], mapper[3], mapper[2026]

def solve(data):
    p1, graph = part1(data)
    for m in permutations(move):
        ret = explore(graph, m)
        if ret:
            x, y = ret[0]
            x2, y2 = ret[1]
            if x - x2 == 18 and y - y2 == -29:
                nx, ny = ret[-1]
                nx += 47 - x
                ny += 30 - y
                p2 = f'{nx},{ny}'
                break

    return p1, p2