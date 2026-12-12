from heapq import heapify, heappop, heappush
from collections import defaultdict
from functools import cache
from itertools import combinations

length = 19

which = {
    'l' : {(i, 0) for i in range(length)},
    'r' : {(i, length - 1) for i in range(length)},
    'u' : {(0, i) for i in range(length)},
    'd' : {(length - 1, i) for i in range(length)}
}

whichm = {
    'l' : (length//2, 0),
    'r' : (length//2, length - 1),
    'u' : (0, length//2),
    'd' : (length - 1, length//2)
}

invert = {
    'l' : 'r',
    'r' : 'l',
    'u' : 'd',
    'd' : 'u'
}
INF = 10**18
moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]
def solve(data):
    rooms = {}
    mundane_shortest = {}

    for room in data.split('\n\n\n'):
        name, r, m = room.split('\n\n')
        name = name[-3]
        r = r.split('\n')
        m = m.split('\n')
        rooms[name] = [r, m]
        for d1, d2 in combinations(which, 2):
            vis = [[-1] * length for _ in range(length)]
            x, y = whichm[d1]
            bfs = [(x, y)]
            vis[x][y] = 0
            for x, y in bfs:
                for dx, dy in moves:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < length and 0 <= ny < length and m[nx][ny] == '.' and vis[nx][ny] == -1:
                        vis[nx][ny] = vis[x][y] + 1
                        bfs.append((nx, ny))
            x, y = whichm[d2]
            dist = vis[x][y]
            mundane_shortest[name, d1, d2] = dist
            mundane_shortest[name, d2, d1] = dist
            mundane_shortest[name, d1, d1] = 0
            mundane_shortest[name, d2, d2] = 0

    @cache
    def find(room, ent, exi, depth):
        if depth == 9:
            return mundane_shortest[room, ent, exi]

        graph = defaultdict(list)
        r = rooms[room][0]
        for x in range(length):
            for y in range(length):
                roomin = r[x][y]
                for d1, d2 in combinations(which, 2):
                    dist = find(roomin, d1, d2, depth + 1)
                    if dist != -1:
                        graph[x, y, d1].append((x, y, d2, dist))
                        graph[x, y, d2].append((x, y, d1, dist))
                        
                for reach, (dx, dy) in zip(which, moves):
                    end = invert[reach]
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < length and 0 <= ny < length:
                        graph[x, y, end].append((nx, ny, reach, 1))
        heap = []
        vis = defaultdict(lambda : INF)
        for x, y in which[ent]:
            vis[x, y, ent] = 0
            heap.append((0, x, y, ent))
        heapify(heap)
        while heap:
            cost, x, y, enter = heappop(heap)
            if vis[x, y, enter] == cost:
                for nx, ny, direc2, d in graph[x, y, enter]:
                    if vis[nx, ny, direc2] > cost + d:
                        vis[nx, ny, direc2] = cost + d
                        heappush(heap, (cost + d, nx, ny, direc2))
        res = INF
        for x, y in which[exi]:
            roomin = r[x][y]
            res = min(res, vis[x, y, exi])

        return res if res < INF else -1

    return find('T', 'l', 'r', 0)