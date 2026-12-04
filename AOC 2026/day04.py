def mins(string):
    n = len(string)
    for res in range(1, n + 1):
        curr = list(string[:res])
        ptr = res
        ptr2 = 0
        while ptr < n:
            if string[ptr] != "?" and curr[ptr2] != "?" and string[ptr] != curr[ptr2]:
                break
            if curr[ptr2] == "?":
                curr[ptr2] = string[ptr]

            ptr += 1
            ptr2 = (ptr2 + 1) % res
        else:
            return res

def solve(data):
    p1 = 0
    p2 = 0
    idk = ''
    for s in data.split('\n'):
        p1 += mins(s)
        idk += s
    p2 = mins(idk)
    return p1, p2