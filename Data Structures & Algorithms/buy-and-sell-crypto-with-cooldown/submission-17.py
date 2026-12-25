class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # dp = defaultdict(int)
        # def dfs(i, buy):
        #     if i >= len(prices):
        #         return 0
        #     if (i, buy) in dp:
        #         return dp[(i, buy)]
        #     skip = dfs(i+1, buy)
        #     if buy:
        #         profit = dfs(i+1, False) - prices[i]
        #         dp[(i, buy)] = max(profit, skip)
        #     else:
        #         profit = dfs(i+2, True) + prices[i]
        #         dp[(i, buy)] = max(profit, skip)
        #     return dp[(i, buy)]
        # return dfs(0, True)
        n = len(prices)
        dp = [[0] * 2 for _ in range(n+2)]
        dp1, dp2, dp3 = [0] * 2, [0] * 2, [0] * 2

        for i in range(n-1, -1, -1):
            for buy in [True, False]:
                skip = dp2[buy]
                if buy:
                    # dp[i][buy] = max(skip, dp[i+1][False] - prices[i])
                    dp1[buy] = max(skip, dp2[False] - prices[i])
                else:
                    # dp[i][buy] = max(skip, dp[i+2][True] + prices[i])
                    dp1[buy] = max(skip, dp3[True] + prices[i])
            dp1, dp2, dp3 = [0] * 2, dp1, dp2
        print(dp1, dp2, dp3)
        return dp2[True]