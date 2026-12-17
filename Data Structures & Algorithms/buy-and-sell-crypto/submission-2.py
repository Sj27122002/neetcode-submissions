class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest = prices[0]
        best = 0
        for i in range(1,len(prices)):
            if prices[i] <= lowest:
                lowest = prices[i]
            gain = prices[i] - lowest
            best = max(gain,best)
        return best