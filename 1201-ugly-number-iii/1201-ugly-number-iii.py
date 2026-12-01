class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def count(x: int) -> int:
            return x // a + x // b + x // c - x // lab - x // lbc - x // lac + x // labc
        
        lab = math.lcm(a, b)
        lbc = math.lcm(b, c)
        lac = math.lcm(a, c)
        labc = math.lcm(lab, c)
        lo, hi = 0, 2 * 10**9
        while lo + 1 < hi:
            mid = lo + (hi - lo) // 2

            if count(mid) < n:
                lo = mid
            else:
                hi = mid
        return hi