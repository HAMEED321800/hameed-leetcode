class Solution:
    
    def find_nse(self, arr: list[int]) -> list[int]:
        n = len(arr)
        nse = [n] * n
        stack = []

        for i in range(n - 1, -1, -1):
            while stack and arr[stack[-1]] >= arr[i]:
                stack.pop()

            if stack:
                nse[i] = stack[-1]

            stack.append(i)

        return nse

    def largestRectangleArea(self, heights: list[int]) -> int:
        n = len(heights)
        nse = self.find_nse(heights)
        stack = []
        maxArea = 0

        for i in range(n):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()

            # Find PSE on the fly
            pse = stack[-1] if stack else -1
            stack.append(i)

            maxArea = max(maxArea, heights[i] * (nse[i] - pse - 1))
        return maxArea            