class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [[0] * 2 for _ in range(n+2)]
        for i in range(n-1, -1, -1):
            for buy in [True, False]:
                skip = dp[i+1][buy]
                if buy:
                    profit = dp[i+1][not buy] - prices[i]
                    dp[i][buy] = max(skip, profit)
                else:
                    profit = dp[i+2][not buy] + prices[i]
                    dp[i][buy] = max(skip, profit)
        return dp[0][True]