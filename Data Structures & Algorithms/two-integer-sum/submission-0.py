class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_missing = {}
        for i in range(len(nums)):
            if nums[i] in num_missing:
                return [num_missing[nums[i]], i]
            
            num_missing[target - nums[i]] = i

        return [-1, -1]
            