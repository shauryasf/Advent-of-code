from collections import Counter

def solve(data):
    d = Counter(list(map(int, data.split('\n'))))
    d2 = sorted(d, key = lambda x : d[x])
    return d2[-1] * d2[-2] * d2[-3], d2[0] * d2[1] * d2[2]