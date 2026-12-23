class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_buy = prices[0]
        maxP = 0

        for price in prices:
            if price < min_buy :
                min_buy = price
            profit = price - min_buy
            maxP = max(maxP , profit)
        return maxP