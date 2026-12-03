class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        tp=0
        for i in range(1,len(prices)):
            if prices[i]>prices[i-1]:
                tp+=prices[i]-prices[i-1]
        return tp