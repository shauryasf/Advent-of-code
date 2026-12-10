from dotenv import load_dotenv
import sys
import os
from collections import Counter, defaultdict, deque
import re, requests
from itertools import product, combinations, zip_longest, permutations
import datetime
from bisect import bisect_left, bisect_right
from functools import lru_cache
from parse import parse
from math import gcd, isqrt, ceil, floor
from functools import cache
from time import time
from heapq import heappush, heappop
from collections import defaultdict
from z3 import *

day = 10
year = 2026
sys.setrecursionlimit(10000000)
load_dotenv()

session = os.getenv("SESSION")

# d = requests.get(f"https://adventofcode.com/{year}/day/{day}/input", cookies={"session": session}).text.strip('\n')
# d = input()
with open(r'C:\Users\shaur\OneDrive\Desktop\Mycodes\cp\aoc\inp.txt') as f:
    d = f.read()

moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
INF = 10**8

def manhattan(curr, final):
    res = 0
    for a, b in zip(curr, final):
        x, y = a
        x2, y2 = b
        res += abs(x - x2) + abs(y - y2)

    return res

def find(grid):
    g = grid.split('\n')
    n = len(g)
    m = len(g[0])
    bfs = []
    goals = []
    # print('\n'.join(''.join(row) for row in g))
    vis = defaultdict(lambda : INF)
    for i in range(n):
        for j in range(m):
            if g[i][j] == '@':
                bfs.append((i, j))
            elif g[i][j] == 'S':
                goals.append((i, j))
    start = tuple(bfs)
    goal = tuple(goals)
    c = manhattan(start, goal)
    heap = [(c , start)]
    vis[start] = 0
    # print(bfs, goal)
    
    while heap:
        cost, node = heappop(heap)
        c = manhattan(node, goal)
        if cost == vis[node] + c:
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
                c = manhattan(child, goal)
                if valid and vis[child] > vis[node] + 1:
                    vis[child] = vis[node] + 1
                    if child == goal:
                        return vis[child]
                    heappush(heap, (vis[node] + c + 1, child))
def solve(data):

    grids = data.split('\n\n')
    res = 1
    # print(len(grids))
    for grid in grids:
        ret = find(grid)
        res *= ret
        print(ret)


    return res


    # return '\n'.join(''.join(row) for row in grid)
print(solve(d))