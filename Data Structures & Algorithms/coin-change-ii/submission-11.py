class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        # dp = [[0] * (amount + 1) for _ in range(n+1)]
        dp1, dp2 = [0] * (amount + 1), [0] * (amount + 1)
        dp1[0], dp2[0] = 1, 1
        # for i in range(n):
        #     dp[i][0] = 1
        for i in range(n-1, -1, -1):
            for a in range(1, amount+1):
                # skip = dp[i+1][a]
                # take = dp[i][a - coins[i]] if a >= coins[i] else 0
                # dp[i][a] = skip + take
                skip = dp2[a]
                take = dp1[a - coins[i]] if a >= coins[i] else 0
                dp1[a] = skip + take
            dp1, dp2 = [0] * (amount + 1), dp1
            dp1[0] = 1
            # print(dp1, dp2) 
        return dp2[amount]
        # return dp[0][amount]