class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = []
        best = 0
        for i in range(len(prices)):
            for j in range(i+1,len(prices)):
                gain = prices[j] - prices[i]
                if gain<=0:
                    profit.append(0)
                else:
                    profit.append(gain)
                    best = max(best, gain)
        return best