class Solution:
    def candyCrush(self, board: list[list[int]]) -> list[list[int]]:
        def crush(i: int, j: int) -> None:
            for y in range(n):
                p = m - 1
                for x in reversed(range(m)):
                    if board[x][y] > 0:
                        board[p][y] = board[x][y]
                        p -= 1
                for x in range(p + 1):
                    board[x][y] = 0

        m, n = len(board), len(board[0])
        while True:
            clear = True
            for a in range(m):
                for b in range(n):
                    if board[a][b] != 0:
                        v = abs(board[a][b])
                        if b < n - 2 and abs(board[a][b]) == abs(board[a][b + 1]) == abs(board[a][b + 2]):
                            board[a][b] = board[a][b + 1] = board[a][b + 2] = -v
                            clear = False
                        if a < m - 2 and abs(board[a][b]) == abs(board[a + 1][b]) == abs(board[a + 2][b]):
                            board[a][b] = board[a + 1][b] = board[a + 2][b] = -v
                            clear = False

            if clear:
                break

            crush(0, 0)
        return board