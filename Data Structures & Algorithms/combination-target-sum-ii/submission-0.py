class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        comb = []

        def backtrack(i, total):
            if total > target:
                return

            if i >= len(candidates):
                if total == target:
                    res.append(comb.copy())
                return

            comb.append(candidates[i])
            backtrack(i + 1, total + candidates[i])
            comb.pop()

            while i < len(candidates) - 1 and candidates[i] == candidates[i + 1]:
                i += 1

            backtrack(i + 1, total)

        backtrack(0, 0)
        return res