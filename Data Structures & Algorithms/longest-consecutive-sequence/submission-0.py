class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        idea:
            starting from the lowest number in a set, keep on looking for next one and pop from set.

        wcs there's never a longer sequence than 1 so we iterate all
        bcs we have one single consecutive sequence


        as there are repeats handling as set should take out that scenario    
        """

        if len(nums) == 0:
            return 0
        
        num_set = set(nums)

        longest_ss = 1
        while num_set:
            lowest_val = min(num_set)
            curr_ss = 1
            num_set.remove(lowest_val)
            while lowest_val + 1 in num_set:
                curr_ss += 1
                lowest_val += 1
                num_set.remove(lowest_val)
            
            longest_ss = curr_ss if curr_ss > longest_ss else longest_ss

        return longest_ss