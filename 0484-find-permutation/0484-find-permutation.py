class Solution:
    def findPermutation(self, s: str) -> list[int]:
        dcount = 1
        num = 1
        res = []
        for c in chain(s, "I"):
            if c == "D":
                dcount += 1
            else:
                for i in reversed(range(1, dcount)):
                    res.append(num + i)
                res.append(num)
                num += dcount
                dcount = 1
        return res