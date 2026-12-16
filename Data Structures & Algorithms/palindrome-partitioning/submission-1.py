class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        substring = []

        def palindrome(word):
            for i in range(len(word)//2):
                if word[i] != word[len(word) - 1 - i]:
                    return False
            return True

        def backtrack(i):
            if i >= len(s):
                res.append(substring.copy())
                return

            for j in range(i, len(s)):
                if palindrome(s[i:j + 1]):
                    substring.append(s[i:j + 1])
                    backtrack(j + 1)
                    substring.pop()

        backtrack(0)
        return res