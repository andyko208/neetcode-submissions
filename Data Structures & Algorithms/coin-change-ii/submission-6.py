class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins.sort()
        dp = [[-1] * (amount + 1) for _ in range(len(coins))]
        def dfs(i, a):
            if a == 0:
                return 1
            if i >= len(coins):
                return 0
            if dp[i][a] != -1:
                return dp[i][a]
            dp[i][a] = dfs(i+1, a) + dfs(i, a - coins[i]) if a >= coins[i] else 0
            return dp[i][a]
        # print(dp)
        return dfs(0, amount)