class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        temp = []

        def dfs(i):
            summ = sum(temp)
            if summ > target or i >= len(nums):
                return
            
            if summ == target:
                res.append(temp.copy())
                return
            
            for j in range(i, len(nums)):
                temp.append(nums[j])
                dfs(j)
                temp.pop()

            return
        dfs(0)
        return res