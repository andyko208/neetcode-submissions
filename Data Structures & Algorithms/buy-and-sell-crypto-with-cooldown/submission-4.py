class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}
        def dfs(i: int, buy: bool):
            # base case
            if i >= len(prices):
                return 0
            if (i, buy) in dp:
                return dp[(i, buy)]
            # default option to skip to next
            skip = dfs(i+1, buy)
            # buy at the current step
            if buy:
                profit = dfs(i+1, False) - prices[i]
                dp[(i, buy)] = max(skip, profit)
                return dp[(i, buy)]
            else:
                profit = dfs(i+2, True) + prices[i]
                dp[(i, buy)] = max(skip, profit)
                return dp[(i, buy)]
        return dfs(0, True)