class Solution:
    def numDistinctIslands(self, grid: list[list[int]]) -> int:
        def getIsland(x: int, y: int, seen: SET[Tuple[int, int]]) -> List[Tuple[int, int]]:
            def dfs(a: int, b: int) -> None:
                island.append((a - x, b - y))
                for c, d in [(a + 1, b), (a, b + 1), (a - 1, b), (a, b - 1)]:
                    if 0 <= c < m and 0 <= d < n and grid[c][d] == 1 and (c, d) not in seen:
                        seen.add((c, d))
                        dfs(c, d)

            island = []
            dfs(x, y)
            return island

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
            uniques.add(frozenset(island))
        
        return len(uniques)
