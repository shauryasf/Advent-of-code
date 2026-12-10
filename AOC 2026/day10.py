from heapq import heappush, heappop
from collections import defaultdict

moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
INF = 1000

def heuristic(curr, dist):
    val = 0
    for x, y in curr:
        val = max(val, dist[x][y])

    return val
        

def p1(grid):
    g = grid.split('\n')
    n = len(g)
    m = len(g[0])
    starts = []
    goals = []
    for i in range(n):
        for j in range(m):
            if g[i][j] == '@':
                starts.append((i, j))
            elif g[i][j] == 'S':
                goals.append((i, j))



    bfs = goals.copy()
    vis2 = [[-1] * m for _ in range(n)]
    for x, y in goals:
        vis2[x][y] = 0

    for x, y in bfs:
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < m and vis2[nx][ny] == -1 and g[nx][ny] != '#':
                vis2[nx][ny] = vis2[x][y] + 1
                bfs.append((nx, ny))
    score = 0
    for x, y in starts:
        score += vis2[x][y]

    return tuple(starts), tuple(goals), score, vis2

def find(grid, start, goal, dist):
    g = grid.split('\n')
    n = len(g)
    m = len(g[0])
    vis = defaultdict(lambda : INF)
    c = heuristic(start, dist)
    heap = [(c, start)]
    vis[start] = 0

    while heap:
        cost, node = heappop(heap)
        h = heuristic(node, dist)
        if vis[node] + h == cost:
            for dx, dy in moves:
                child = []
                valid = False
                for x, y in node:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < n and 0 <= ny < m and g[nx][ny] != '#':
                        child.append((nx, ny))
                        valid = True
                    else:
                        child.append((x, y))
                child = tuple(child)
                if valid and vis[child] > vis[node] + 1:
                    vis[child] = vis[node] + 1
                    h2 = heuristic(child, dist)
                    if child == goal:
                        return vis[child]
                    heappush(heap, (vis[child] + h2, child))
def solve(data):

    grids = data.split('\n\n')
    part1 = 1
    part2 = 1
    for grid in grids:
        start, goal, ret, dist = p1(grid)
        part1 *= ret
        ret2 = find(grid, start, goal, dist)
        part2 *= ret2

    return part1, part2