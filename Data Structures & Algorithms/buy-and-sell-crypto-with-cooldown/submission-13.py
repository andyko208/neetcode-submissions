class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [[0] * 2 for _ in range(n+2)]
        dp1, dp2, dp3 = [0] * 2, [0] * 2, [0] * 2
        for i in range(n-1, -1, -1):
            for buy in [True, False]:
                skip = dp2[buy]
                if buy:
                    profit = dp2[not buy] - prices[i]
                    dp1[buy] = max(skip, profit)
                else:
                    profit = dp3[not buy] + prices[i]
                    dp1[buy] = max(skip, profit)
            dp1, dp2, dp3 = [0] * 2, dp1, dp2
        return dp2[True]