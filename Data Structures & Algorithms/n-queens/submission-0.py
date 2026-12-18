class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        board = [["."] * n for i in range(n)]

        def backtrack(r):
            if r >= n:
                copy = ["".join(row) for row in board]                    
                res.append(copy)
                return

            for i in range(n):
                if is_valid(r,i):
                    board[r][i] = "Q"
                    backtrack(r + 1)
                    board[r][i] = "."

        def is_valid(r, c):
            for i in range(1, n - c):
                if board[r-i][c+i] == "Q":
                    return False
            for i in range(1, c + 1):
                if board[r-i][c-i] == "Q":
                    return False
            for i in range(r):
                if board[i][c] == "Q":
                    return False
            return True

        backtrack(0)
        return res