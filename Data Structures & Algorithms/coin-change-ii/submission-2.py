class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins.sort()
        memo = [[-1] * (amount + 1) for _ in range(len(coins) + 1)]
        def dfs(i, a):
            if a == 0:
                return 1
            if i >= len(coins):
                return 0
            if memo[i][a] != -1:
                return memo[i][a]

            memo[i][a] = dfs(i + 1, a) + dfs(i, a - coins[i]) if a >= coins[i] else 0
            return memo[i][a]
        # print(memo)
        return dfs(0, amount)