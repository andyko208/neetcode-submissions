class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}
        def dfs(i, buy):
            # base case to return
            if i >= len(prices):
                return 0
            if (i, buy) in memo:
                return memo[(i, buy)]
            # don't do anything current step
            skip = dfs(i+1, buy)
            # buy at the current step
            if buy:
                bought = dfs(i+1, not buy) - prices[i]
                # returning whichever option gives more profit
                memo[(i, buy)] = max(skip, bought)
                return memo[(i, buy)]
            # sell at the current step
            else:
                sold = dfs(i+2, not buy) + prices[i]
                # returning whichever option gives more profit
                memo[(i, buy)] = max(skip, sold)
                return memo[(i, buy)]
        return dfs(0, True)