from collections import Counter
from itertools import permutations

def walk(string):
    s = 'roygbv'
    curr = 0
    res = 0
    for char in string:
        while (s[curr] != char):
            res += 1
            curr = (curr + 1) % 6
    return res

def solve(data):
    p1 = walk(data)
    p2 = 0
    c = Counter(data)
    for i in permutations('roygbv'):
        string = ''
        for char in i:
            string += char * c[char]

        p2 = max(p2, walk(string))

    return p1, p2