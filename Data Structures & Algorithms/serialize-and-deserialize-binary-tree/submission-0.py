# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ""

        res = ""

        def dfs(cur):
            nonlocal res
            if not cur:
                res += ",N"
                return
            if res:
                res += f",{cur.val}"
            else:
                res += str(cur.val)

            dfs(cur.left)
            dfs(cur.right)
            return
        dfs(root)
        
        return res

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None

        txt = data.split(",")
        i = 0

        def dfs():
            nonlocal i
            if txt[i] == "N":
                i += 1
                return None
            root = TreeNode(txt[i])
            i += 1
            root.left = dfs()
            root.right = dfs()
            
            return root

        return dfs()
