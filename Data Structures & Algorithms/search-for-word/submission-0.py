class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROW = len(board)
        COL = len(board[0])

        def dfs(i, row, col):
            if row >= ROW or row < 0 or col >= COL or col < 0 or (row, col) in visited:
                return False

            if word[i] == board[row][col]:
                if i == (len(word) - 1):
                    return True

                visited.add((row, col))
                res = (dfs(i + 1, row + 1, col)
                or dfs(i + 1, row - 1, col)
                or dfs(i + 1, row, col + 1)
                or dfs(i + 1, row, col - 1))

                visited.remove((row,col))
                return res

        for i in range(ROW):
            for j in range(COL):
                visited = set()
                if dfs(0,i,j):
                    return True

        return False