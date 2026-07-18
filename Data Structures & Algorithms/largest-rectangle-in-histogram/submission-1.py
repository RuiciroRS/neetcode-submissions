class Solution:
    """
       4 things to take into account. 
        The smallest height within the rectangle is h
        b is the difference in indexes
        we need to stablish a left and right wall
        naive approach all combinations and take as h min(arr[pos:pos2])
    """ 
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = []  # pair: (index, height)

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                maxArea = max(maxArea, height * (i - index))
                start = index
            stack.append((start, h))

        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))
        return maxArea
                
