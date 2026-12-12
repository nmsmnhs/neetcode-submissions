class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res =[]
        temp = []

        def dfs(arr):          
            if len(temp) == len(nums):
                res.append(temp.copy())
                return

            for i in range(len(arr)):
                ar = arr.copy() 
                temp.append(ar[i])
                ar.pop(i)
                dfs(ar)
                temp.pop()

        dfs(nums)
        return res