class Solution:
    def hasPath(self, maze: list[list[int]], start: list[int], destination: list[int]) -> bool:
        m, n = len(maze), len(maze[0])
        dirs = {"R": (0, 1), "L": (0, -1), "U": (-1, 0), "D": (1, 0)}
        start, destination = tuple(start), tuple(destination)

        seen = {start}
        q = [start]
        while q:
            nq = []
            for x, y in q:
                if (x, y) == destination:
                    return True

                for a, b in dirs.values():
                    i, j = x, y
                    while True:
                        i += a
                        j += b

                        if i < 0 or i >= m or j < 0 or j >= n or maze[i][j] == 1:
                            break
                    i, j = i - a, j - b
                    if (i, j) not in seen:
                        seen.add((i, j))
                        nq.append((i, j))
            q = nq
        return False
