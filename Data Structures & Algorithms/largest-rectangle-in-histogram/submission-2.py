class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = max(heights)
        stack = []

        for idx, height in enumerate(heights):
            start = idx
            while stack and height < stack[-1][1]:
                i, h = stack.pop()
                maxArea = max(maxArea, h * (idx - i))
                start = i
            stack.append((start,height))

        while stack:
            i, h = stack.pop()
            maxArea = max(maxArea, h * (len(heights) - i))

        return maxArea