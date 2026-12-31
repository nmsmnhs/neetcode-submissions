class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = {i : set() for i in range(n)}

        for node, nb in edges:
            graph[node].add(nb)
            graph[nb].add(node)

        visited = set()

        def dfs(prev, cur):
            if cur in visited:
                return False

            visited.add(cur)
            for nb in graph[cur]:
                if nb != prev:
                    if not dfs(cur, nb):
                        return False
            return True

        return dfs(0,0) and len(visited) == n