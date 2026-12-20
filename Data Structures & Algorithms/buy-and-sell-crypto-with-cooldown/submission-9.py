class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # walk from back to 0 to fill up each state at (i, buy) and return (0, True)
        n = len(prices)
        dp = [[0] * 2 for _ in range(n+2)]
        for i in range(n-1, -1, -1):
            for buy in [True, False]:
                skip = dp[i+1][buy]
                if buy:
                    profit = dp[i+1][False] - prices[i]
                    dp[i][buy] = max(profit, skip)
                else:
                    profit = dp[i+2][True] + prices[i]
                    dp[i][buy] = max(profit, skip)

        return dp[0][True]