# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        res = float('-inf')

        def dfs(cur):
            nonlocal res
            if not cur:
                return 0
            l = dfs(cur.left)
            r = dfs(cur.right)
            v = cur.val
            curmax = max(r + v, l + v, v)
            res = max(res, curmax, r + l + v)
            return curmax

        dfs(root)

        return res