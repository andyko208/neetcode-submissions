class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}
        def dfs(i, buy):
            # base case
            if i >= len(prices):
                return 0
            if (i, buy) in dp:
                return dp[(i, buy)]
            skip = dfs(i+1, buy)
            if buy:
                profit = dfs(i+1, not buy) - prices[i]
                dp[(i, buy)] = max(profit, skip)
                return dp[(i, buy)]
            else:
                profit = dfs(i+2, not buy) + prices[i]
                dp[(i, buy)] = max(profit, skip)
                return dp[(i, buy)]
        return dfs(0, True)