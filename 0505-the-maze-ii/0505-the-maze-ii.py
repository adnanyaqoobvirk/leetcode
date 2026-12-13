class Solution:
    def shortestDistance(self, maze: list[list[int]], start: list[int], destination: list[int]) -> int:
        m, n = len(maze), len(maze[0])
        dirs = {"R": (0, 1), "L": (0, -1), "U": (-1, 0), "D": (1, 0)}
        start, destination = tuple(start), tuple(destination)
        
        distance = [[inf] * n for _ in range(m)]
        q = [(start[0], start[1], 0)]
        while q:
            nq = []
            for x, y, d in q:
                for a, b in dirs.values():
                    i, j = x, y
                    steps = 0
                    while True:
                        i += a
                        j += b

                        if i < 0 or i >= m or j < 0 or j >= n or maze[i][j] == 1:
                            break
                        steps += 1
                    i, j = i - a, j - b
                    if d + steps < distance[i][j]:
                        distance[i][j] = d + steps
                        nq.append((i, j, d + steps))
            q = nq
        return -1 if distance[destination[0]][destination[1]] == inf else distance[destination[0]][destination[1]]