# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder:
            return None

        hsh = dict()

        for i in range(len(preorder)):
            hsh[inorder[i]] = i

        preidx = 0

        def dfs(l, r):
            nonlocal preidx
            if l > r: 
                return None

            root_val = preorder[preidx]
            preidx += 1

            root = TreeNode(root_val)
            mid = hsh[root_val]

            root.left = dfs(l, mid-1)
            root.right = dfs(mid+1, r)

            return root

        return dfs(0, len(inorder)-1)

        