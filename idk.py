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

        while acopy != a:
            acopy, self.parent[acopy] = self.parent[a], a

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