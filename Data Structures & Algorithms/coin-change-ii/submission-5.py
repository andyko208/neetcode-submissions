class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # sort the coins
        coins.sort()
        # define memo
        memo = [[-1] * (amount + 1) for _ in range(len(coins))]
        # print(memo)
        # define dfs to take a step and amount
        def dfs(i, a):
            # base case to return 1 if amount hits 0
            if a == 0:
                return 1
            # return 0 if i goes out of bounds
            if i >= len(coins):
                return 0
            # memoization
            if memo[i][a] != -1:
                return memo[i][a]
            # update memo[i][a] for skip + take if amount is bigger than the current coin
            memo[i][a] = dfs(i+1, a) + dfs(i, a - coins[i]) if a >= coins[i] else 0
            return memo[i][a]
        # dfs(0, amount)
        return dfs(0, amount)