# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = k
        res = root.val
        def dfs(cur):
            nonlocal count, res
            if not cur: 
                return

            dfs(cur.left)
            if count == 0:
                return

            count -= 1
            if count == 0:
                res = cur.val
                return 
            dfs(cur.right)

        dfs(root)    
        
        return res
