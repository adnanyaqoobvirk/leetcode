class Solution:
    def multiply(self, mat1: list[list[int]], mat2: list[list[int]]) -> list[list[int]]:
        m, k, n = len(mat1), len(mat1[0]), len(mat2[0])
        res = []
        for x in range(m):
            row = []
            for z in range(n):
                val = 0
                for y in range(k):
                    val += mat1[x][y] * mat2[y][z]
                row.append(val)
            res.append(row)
        return res