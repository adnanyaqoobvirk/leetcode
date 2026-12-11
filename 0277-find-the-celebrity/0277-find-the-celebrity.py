# The knows API is already defined for you.
# return a bool, whether a knows b
# def knows(a: int, b: int) -> bool:

class Solution:
    def findCelebrity(self, n: int) -> int:
        a = 0
        b = 1
        while b < n:
            ab = knows(a, b)
            ba = knows(b, a)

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
            if b != a and (not knows(b, a) or knows(a, b)):
                return -1
        
        return a