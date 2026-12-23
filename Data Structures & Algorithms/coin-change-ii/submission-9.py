class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = {}
        def dfs(i, a):
            if a <= 0:
                return 1 if a == 0 else 0
            if i == len(coins):
                return 0
            if (i, a) in dp:
                return dp[(i, a)]
            skip = dfs(i+1, a)
            take = dfs(i, a - coins[i])
            dp[(i, a)] = skip + take
            return dp[(i, a)]
        return dfs(0, amount)