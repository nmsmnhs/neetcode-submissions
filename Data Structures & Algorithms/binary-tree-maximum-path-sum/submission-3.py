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
            curmax = max(r + l + cur.val, r + cur.val, l + cur.val, cur.val)
            res = max(res, curmax)
            return max(r + cur.val, l + cur.val, cur.val)

        dfs(root)

        return res