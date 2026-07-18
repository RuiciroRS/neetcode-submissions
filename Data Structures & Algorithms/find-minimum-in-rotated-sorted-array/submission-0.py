class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        Scenarios for rotation
        if pointer at left is greater than pointer at right, then rotated section.
        else it is a secuential portion
        """
        if len(nums) == 1:
            return nums[0]
        
        left, right = 0, len(nums) - 1
        min_res = float("inf")
        while left <= right:
            mid = (left + right) // 2
            min_res = min(min_res, nums[mid])
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid -1
        
        return min_res