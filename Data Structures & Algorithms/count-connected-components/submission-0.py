class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count = 0
        graph = {i : [] for i in range(n)}

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = set()

        def dfs(par, cur):
            if cur in visited:
                return

            visited.add(cur)
            for nei in graph[cur]:
                if nei != par:
                    dfs(cur, nei)

            return

        for i in range(n):
            if i not in visited:
                count += 1
                dfs(i, i)

        return count