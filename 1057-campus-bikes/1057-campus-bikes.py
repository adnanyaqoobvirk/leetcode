class Solution:
    def assignBikes(self, workers: list[list[int]], bikes: list[list[int]]) -> list[int]:
        h = []
        for i, bike in enumerate(bikes):
            for j, worker in enumerate(workers):
                b1, b2 = bike
                w1, w2 = worker
                d = abs(b1 - w1) + abs(b2 - w2)
                h.append((d, j, i))
        h.sort()
        res = [-1] * len(workers)
        assigned = set()
        for d, j, i in h:
            if res[j] == -1 and i not in assigned:
                res[j] = i
                assigned.add(i)
        return res