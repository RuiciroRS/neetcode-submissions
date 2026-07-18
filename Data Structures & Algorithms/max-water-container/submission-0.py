class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        We want to find the maximum amount of water at any given moment by choosing 2 bars.
        Naive approach would be to compare avery possible pair and store it in a variable

        Can maybe keep two pointers and move them based on the next tallest until they cross.
        """

        left, right = 0, len(heights) - 1
        max_area = 0

        while left < right:
            curr_area = min(heights[left], heights[right]) * (right - left)
            max_area = max(max_area, curr_area)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        
        return int(max_area)