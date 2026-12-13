class Solution:
    def shortestDistance(self, maze: list[list[int]], start: list[int], destination: list[int]) -> int:
        m, n = len(maze), len(maze[0])
        q = [(0, start[0], start[1])]
        distance = [[inf] * n for _ in range(m)]
        distance[start[0]][start[1]] = 0
        while q:
            d, x, y = heappop(q)
            if [x, y] == destination:
                return d

            if d > distance[x][y]:
                continue
            
            for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                i, j = x + dx, y + dy
                steps = 0
                while 0 <= i < m and 0 <= j < n and maze[i][j] != 1:
                    i += dx
                    j += dy
                    steps += 1
                i -= dx
                j -= dy
                if d + steps < distance[i][j]:
                    distance[i][j] = d + steps
                    heappush(q, (d + steps, i, j))
        return -1