class Solution:
    def findMaxAverage(self, A: list[int], K: int) -> float:
        P = [0]
        for x in A:
            P.append(P[-1] + x)

        def possible(x):
            m = P[0]
            for i, v in enumerate(P):
                m = min(m, v-i*x)
                if i+K == len(P): break
                if P[i+K] - (i+K)*x >= m:
                    return True
            return False

        lo, hi = min(A), max(A)
        while hi - lo > .00001:
            mi = (lo + hi) / 2.0
            if possible(mi):
                lo = mi
            else:
                hi = mi
        return lo