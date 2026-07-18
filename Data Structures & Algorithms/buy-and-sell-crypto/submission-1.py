class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowerPrice = prices[0]
        currMax = 0

        for price in prices:
            lowerPrice = min(lowerPrice, price)
            currMax = max(currMax, price - lowerPrice)
        

        return currMax
