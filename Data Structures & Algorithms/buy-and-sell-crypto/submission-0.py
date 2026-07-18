class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        Keep track of the best opportunity seen so far, check profit vs today
        """
        best_price = float("inf")
        max_profit = 0
        for price in prices:
            best_price = min(price, best_price)
            max_profit = max(max_profit, price - best_price)
        
        return max_profit
        