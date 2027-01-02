class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = list(range(len(edges) + 1))
        size = [1] * (len(edges) + 1)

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
                return False

            if size[pv] > size[pu]:
                pv, pu = pu, pv

            size[pu] += size[pv]
            parent[pv] = parent[pu]
            return True

        for u, v in edges:
            if not union(u, v):
                return [u, v]

        