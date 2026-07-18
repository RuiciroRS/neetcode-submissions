class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        idea: iterate through nums multiplying every element in the array.
            On a second pass generate new array where every i element is total_prod/curr_elem

        
        beware: 
            multiple 0s mean whole array is "[0,...,0]"
            one zero means all 0 except that position
            can not divide by 0
            cases for len < 2 already handled by constraints
            
        suppositions:
            reasonable total multiplication (not to go over float limit) seems to be true currently
        """

        num_zeroes = 0
        curr_product = 1

        for num in nums:
            if num == 0:
                num_zeroes += 1
            else:
                curr_product *= num
        
        if num_zeroes > 1:
            return [0]*len(nums)
        
        res = []
        
        if num_zeroes == 1:
            for num in nums:
                if num != 0:
                    res.append(0)
                else:
                    res.append(int(curr_product))
            return res
        
        for num in nums:
            if num != 0:
                res.append(int(curr_product/num))
            else:
                res.append(int(curr_product))

        return res 

        