# The knows API is already defined for you.
# return a bool, whether a knows b
# def knows(a: int, b: int) -> bool:

class Solution:
    def findCelebrity(self, n: int) -> int:
        @cache
        def cknows(x: int, y: int) -> bool:
            return knows(x, y)

        a = 0
        b = 1
        while b < n:
            ab = cknows(a, b)
            ba = cknows(b, a)

            if ab and not ba:
                a = b
                b += 1
            elif not ab and ba:
                b += 1
            else:
                a = b + 1
                b = b + 2

        if a >= n:
            return -1
        
        for b in range(n):
            if b != a and (not cknows(b, a) or cknows(a, b)):
                return -1
        
        return a