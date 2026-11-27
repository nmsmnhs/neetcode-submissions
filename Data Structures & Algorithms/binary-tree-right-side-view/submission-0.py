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
            level = []
            for i in range(len(q)):
                element = q.popleft()
                if element:
                    level.append(element.val)
                    q.append(element.left)
                    q.append(element.right)
            if level:
                res.append(level)
            
        return [i[-1] for i in res]