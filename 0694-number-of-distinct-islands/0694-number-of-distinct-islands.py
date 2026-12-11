class Solution:
    def numDistinctIslands(self, grid: list[list[int]]) -> int:
        def getIsland(x: int, y: int, seen: SET[Tuple[int, int]]) -> List[str]:
            def dfs(a: int, b: int, direction: str) -> None:
                island.append(direction)
                for c, d, di in [(a + 1, b, "D"), (a, b + 1, "R"), (a - 1, b, "U"), (a, b - 1, "L")]:
                    if 0 <= c < m and 0 <= d < n and grid[c][d] == 1 and (c, d) not in seen:
                        seen.add((c, d))
                        dfs(c, d, di)
                island.append("0")

            island = []
            dfs(x, y, "0")
            return "".join(island)

        def getIslands() -> List[List[Tuple[int, int]]]:
            seen = set()
            res = []
            for i in range(m):
                for j in range(n):
                    if grid[i][j] == 1 and (i, j) not in seen:
                        seen.add((i, j))
                        res.append(getIsland(i, j, seen))
            return res
        
        m, n = len(grid), len(grid[0])
        
        islands = getIslands()
        
        uniques = set()
        for island in islands:
            uniques.add(island)
        
        return len(uniques)
