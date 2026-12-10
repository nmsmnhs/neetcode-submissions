class TrieNode:
    def __init__(self):
        self.children = dict()
        self.end = False
        self.idx = 0

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        cur = root
        res = []
        visited = set()

        for i in range(len(words)):
            cur = root
            for char in words[i]:
                if char not in cur.children:
                    cur.children[char] = TrieNode()
                cur = cur.children[char]
            cur.end = True
            cur.idx = i

        def dfs(node, r, c):
            if r < 0 or c < 0 or r >= len(board) or c >= len(board[0]) or (r,c) in visited:
                return

            visited.add((r, c))
            char = board[r][c]
            if char in node.children:
                matched = node.children[char]
                if matched.end:
                    if matched.idx >= 0:
                        res.append(words[matched.idx])
                    matched.idx = -1

                dfs(matched, r + 1, c)
                dfs(matched, r - 1, c)
                dfs(matched, r, c + 1)
                dfs(matched, r, c - 1)
            visited.discard((r, c))

            return

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] in root.children:
                    dfs(root, i, j)

        return res