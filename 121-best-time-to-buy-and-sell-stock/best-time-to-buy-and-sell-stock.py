class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        #brute force 
        #O(n^2),O(1)
        # maxprofit = 0
        # n = len(prices)
        # for i in range (n):
        #     for j in range(i+1,n):
        #         profit = prices[j] - prices[i]

        #         if profit > maxprofit:
        #             maxprofit = profit
        # return maxprofit

        #sliding window - O(n), O(1)
        left = 0 
        right = 1
        maxprof = 0
        while right < len(prices):
            if prices[left] < prices[right]:
                profit = prices[right] - prices[left]
                maxprof = max(maxprof, profit)
            else:
                left = right
            
            right += 1      
        return maxprof

        #dp - O(n) , O(n)
        # n = len(prices)
        # dp = [0] * n

        # min_price = prices[0]
        # for i in range(1, n):
        #     min_price = min(min_price, prices[i])

        #     profit = prices[i] - min_price

        #     dp[i] = max(dp[i-1], profit)

        # return dp[n-1]