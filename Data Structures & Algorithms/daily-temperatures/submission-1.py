class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if not temperatures: 
            return []

        q = []
        res = [0] * len(temperatures)

        for idx, temp in enumerate(temperatures):
            while q and temp > q[-1][1]:
                i, t =  q.pop()
                res[i] = idx - i

            q.append((idx,temp))

        return res

