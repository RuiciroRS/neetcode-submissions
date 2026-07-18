class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        Given that i want to return the numbers i dont care bout indexes
        First thing that pops to mind is sorting them to be able to pick the first one
        and do a two pointer approach in the rest of the array.
        Caveat is that after a combination works, i need to guarantee one of the numbers is
        different so ill move left pointer
        """

        start = 0
        res = []
        nums = sorted(nums)
        while start < len(nums) - 2:
            if nums[start] > 0:
                break
            if start > 0 and nums[start] == nums[start - 1]:
                start += 1
                continue
            
            left = start + 1
            right = len(nums) - 1
            while left < right:
                curr_sum = nums[start] + nums[left] + nums[right]
                if  curr_sum == 0:
                    res.append([nums[start], nums[left], nums[right]])
                    left += 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                elif curr_sum < 0:
                    left += 1
                else:
                    right -= 1
            start += 1
        
        return res

