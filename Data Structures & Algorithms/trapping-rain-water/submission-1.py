class Solution:
    def trap(self, height: List[int]) -> int:
        leftMax = []
        currMax = -1
        for i in range(len(height)):
            currMax = max(currMax, height[i])
            leftMax.append(currMax)
        
        res = 0
        rightMax = -1
        for i in range(len(height) - 1, -1, -1):
            rightMax = max(rightMax, height[i])
            res = res + min(rightMax, leftMax[i]) - height[i]
        
        return res