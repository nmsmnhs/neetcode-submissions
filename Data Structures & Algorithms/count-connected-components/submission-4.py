class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        res = n

        parent = list(range(n))
        size = [1] * n

        def find(node):
            cur = node
            while cur != parent[cur]:
                parent[cur] = parent[parent[cur]]
                cur = parent[cur]
            return cur

        def union(u, v):
            pu = find(u)
            pv = find(v)

            if pu == pv:
                return False #same component

            if size[pv] > size[pu]:
                pv, pu = pu, pv

            size[pu] += size[pv]
            parent[pv] = pu
            return True

        for u, v in edges:
            if union(u, v):
                res -= 1

        return res