class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        availableNums = set()
        for num in nums:
            availableNums.add(num)
        res = 0
        for num in nums:
            if num - 1 in availableNums:
                continue
            
            currNum = num + 1
            currRes = 1

            while currNum in availableNums:
                currRes += 1
                currNum += 1
            
            res = max(currRes, res)
        
        return res