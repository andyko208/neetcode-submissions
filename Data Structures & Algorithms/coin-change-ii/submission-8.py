class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins.sort()
        n = len(coins)
        dp = [[0] * (amount + 1) for _ in range(n+1)]
        dp1, dp2 = [0] * (amount + 1), [0] * (amount + 1)
        dp1[0], dp2[0] = 1, 1
        for i in range(n-1, -1, -1):
            for a in range(1, amount+1):
                # dp[i][a] = dp[i+1][a] + dp[i][a-coins[i]] if a >= coins[i] else dp[i][a]
                dp1[a] = dp2[a] + dp1[a-coins[i]] if a >= coins[i] else dp1[a]
            dp1, dp2 = [0] * (amount + 1), dp1
            dp1[0] = 1
        # return dp[0][amount]
        return dp2[amount]
        # def dfs(i, a):
        #     if a == 0:
        #         return 1
        #     if i >= len(coins):
        #         return 0
        #     if dp[i][a] != -1:
        #         return dp[i][a]
        #     dp[i][a] = dfs(i+1, a) + dfs(i, a - coins[i]) if a >= coins[i] else 0
        #     return dp[i][a]
        # # print(dp)
        # return dfs(0, amount)