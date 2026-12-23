class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        q = deque()
        fresh = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append([r, c])

        def bfs(r, c):
            nonlocal fresh
            if r < 0 or c < 0 or r >= ROWS or c >= COLS:
                return

            if grid[r][c] != 1:
                return

            grid[r][c] = 2
            fresh -= 1
            q.append([r, c])

        time = 0
        while fresh and q:
            for i in range(len(q)):
                r, c = q.popleft()
                bfs(r + 1, c)
                bfs(r - 1, c)
                bfs(r, c + 1)
                bfs(r, c - 1)
            time += 1

        return -1 if fresh else time

            