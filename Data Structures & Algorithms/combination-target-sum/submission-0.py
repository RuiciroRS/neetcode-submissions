class Solution:
    """
    Find all possible combinations in nums that add up to target

    Typical thinking of either take current or jump to the next
    """
    
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def backtrack(curr_nums, missing, index):
            if missing < 0 or index >= len(nums):
                return
            
            if missing == 0:
                res.append(curr_nums.copy())
                return
            
            curr_nums.append(nums[index])
            backtrack(curr_nums, missing - nums[index], index)
            curr_nums.pop()
            backtrack(curr_nums, missing, index + 1)
        
        backtrack([], target, 0)
        return res
        
            