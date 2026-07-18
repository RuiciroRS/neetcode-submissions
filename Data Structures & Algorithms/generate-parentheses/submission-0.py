class Solution:
    """
     I have the main idea behind the concept. Either add (if possible) or not add. 
     This adding portion can be both, openning or closing parenthesis. for each movement, 
     there can either be more opened or a closed one.
     Approach: keep track of left and right insertions made. and in an inner function keep 
     current string generated. when both left and right are "N" we add it to return res.

     we may add either so we have to attempt both left += 1 and right += 1

     it fails if either goes over N so maybe that's the first check for internal function. 
     also we always first need a left parenthesis so my first scenario is l 0, r 0 s ( 
    """
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def checkCurrent(left, right, s):
            if left > n or right > n or right > left:
                return
            if left == n and right == n:
                res.append(s)
                return
            
            checkCurrent(left + 1, right, s + "(")
            checkCurrent(left, right + 1, s + ")")
        
        checkCurrent(0, 0, "")
        return res

            
        