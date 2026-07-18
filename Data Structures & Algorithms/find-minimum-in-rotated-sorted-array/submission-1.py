class Solution:
    def findMin(self, nums: List[int]) -> int:
        # When rottating it can be either normal or we can have lower numbers in the end.
        left, right = 0, len(nums) - 1
        res = float("inf")
        while left <= right:
            mid = (left + right) // 2
            res = min(res, nums[mid])
            if nums[right] <= nums[mid]:
                left = mid + 1
            else:
                right = mid - 1
        
        return res