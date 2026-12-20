class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0
        ROW = len(grid)
        COL = len(grid[0])

        def dfs(i, j):
            if i < 0 or j < 0 or i >= ROW or j >= COL:
                return 0

            if grid[i][j] == 1:
                grid[i][j] = 0

                return (1+ dfs(i + 1, j)
                + dfs(i - 1, j)
                + dfs(i, j + 1)
                + dfs(i, j - 1))
            else:
                return 0

        for i in range(ROW):
            for j in range(COL):
                max_area = max(max_area, dfs(i, j))

        return max_area
                