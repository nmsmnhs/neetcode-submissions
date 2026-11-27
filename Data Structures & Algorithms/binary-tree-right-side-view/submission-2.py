from collections import deque 
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = deque()
        q.append(root)
        res = []

        while q:
            right = None
            for i in range(len(q)):
                element = q.popleft()
                if element:
                    right = element.val
                    q.append(element.left)
                    q.append(element.right)
            if right:
                res.append(right)
            
        return res