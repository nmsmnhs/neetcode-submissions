class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROW = len(grid)
        COL = len(grid[0])
        INF = 2147483647

        q = deque()
        v = set()

        def bfs(r, c):
            if r < 0 or c < 0 or r == ROW or c == COL or (r, c) in v or grid[r][c] == -1:
                return
            q.append([r, c])
            v.add((r, c))
            
        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 0:
                    q.append([r, c])
                    v.add((r, c))

        dist = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                bfs(r + 1, c)
                bfs(r - 1, c)
                bfs(r, c + 1)
                bfs(r, c - 1)
            dist += 1

