# The knows API is already defined for you.
# return a bool, whether a knows b
# def knows(a: int, b: int) -> bool:

class Solution:
    def findCelebrity(self, n: int) -> int:
        @cache
        def cknows(x: int, y: int) -> bool:
            return knows(x, y)

        a = 0
        for b in range(1, n):
            if cknows(a, b):
                a = b
        
        for b in range(n):
            if b != a and (not cknows(b, a) or cknows(a, b)):
                return -1
        
        return a