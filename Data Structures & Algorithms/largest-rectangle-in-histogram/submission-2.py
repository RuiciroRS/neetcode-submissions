class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # naive approach calculate everyone and determine O(n2) nested for loops
        n = len(heights)
        stack = []

        leftMost = [-1] * n
        for i in range(n):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                leftMost[i] = stack[-1]
            stack.append(i)
        
        stack = []
        rightMost = [n] * n
        for i in range(n-1, -1, -1):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                rightMost[i] = stack[-1]
            stack.append(i)
        
        res = 0
        for i in range(n):
            leftMost[i] += 1
            rightMost[i] -= 1
            res = max(res, heights[i] * (rightMost[i] - leftMost[i] + 1))
        

        return res