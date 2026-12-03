def count(points, isp1 = False):
    seen = set()
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            x, y = points[i]
            x2, y2 = points[j]
            dy = y2 - y
            dx = x2 - x
            if dx < 0:
                dx = abs(dx)
                dy = -dy
            seen.add((abs(x2 - x) + abs(y2 - y), x + x2, y + y2, dy, dx))
    res = 0

    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            x, y = points[i]
            x2, y2 = points[j]
            dy = y2 - y
            dx = x2 - x
            if dx < 0:
                dx = abs(dx)
                dy = -dy
            if (not isp1 or dy == dx) and (abs(x2 - x) + abs(y2 - y), x + x2, y + y2, -dx, dy) in seen:
                res += 1
    
    return res

def solve(data):
    mat = data.split('\n')
    n, m = len(mat), len(mat[0])
    points = []
    for i in range(n):
        for j in range(m):
            if mat[i][j] == "#":
                points.append((i, j))

    return count(points, isp1=True), count(points)