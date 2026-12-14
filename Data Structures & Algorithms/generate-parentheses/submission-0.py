class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        temp = []

        def dfs(opened, close):
            if len(temp) == n*2 and opened == close:
                res.append("".join(temp))
                return

            if opened < n:
                temp.append("(")
                dfs(opened + 1, close)
                temp.pop()

            if close < opened:
                temp.append(")")
                dfs(opened, close + 1)
                temp.pop()
            
        dfs(0, 0)
        return res
