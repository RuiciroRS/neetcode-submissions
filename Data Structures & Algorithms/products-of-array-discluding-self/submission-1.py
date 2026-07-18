class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        num_zeroes = 0
        total_product = 1
        for n in nums:
            if n == 0:
                num_zeroes += 1
            else:
                total_product = total_product * n
        
        if num_zeroes > 1:
            return [0] * len(nums)
        
        res = []
        
        if num_zeroes == 1:
            for n in nums:
                if n == 0:
                    res.append(total_product)
                else:
                    res.append(0)
            return res
        
        
        for n in nums:
            if n == 0:
                res.append(total_product)
            else:
                res.append(int(total_product/n))
        
        return res