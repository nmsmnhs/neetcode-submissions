"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from collections import defaultdict

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        clones = dict()

        def dfs(node): # i is value of node
            if node in clones:
                return clones[node]
                
            cur = Node(node.val)
            clones[node] = cur

            for i in node.neighbors:              
                cur.neighbors.append(dfs(i))
            return cur

        return dfs(node)
