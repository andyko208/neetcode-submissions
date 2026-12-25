class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        # # Time: O(m * n)
        # # Space: O(m * n)
        # dp = defaultdict(int)
        # def dfs(i, j):
        #     if i >= len(s):
        #         return 1 if j == len(t) else 0
        #     if (i, j) in dp:
        #         return dp[(i, j)]
        #     dp[(i, j)] = dfs(i+1, j)
        #     if i < len(s) and j < len(t) and s[i] == t[j]:
        #         dp[(i, j)] += dfs(i+1, j+1)
        #     return dp[(i, j)]
        # return dfs(0, 0)
        m, n = len(s), len(t)
        dp = [[0] * (n+1) for _ in range(m+1)]
        dp1, dp2 = [0] * (n+1), [0] * (n+1)
        dp1[n], dp2[n] = 1, 1
        # for i in range(m):
        #     dp[i][n] = 1
        # dp[m][n] = 1
        for i in range(m-1, -1, -1):
            for j in range(n-1, -1, -1):
                # dp[i][j] = dp[i+1][j]
                dp1[j] = dp2[j]
                if s[i] == t[j]:
                    # dp[i][j] += dp[i+1][j+1]
                    dp1[j] += dp2[j+1]
            dp1, dp2 = [0] * (n+1), dp1
            dp1[n] = 1
        # print(dp)
        # return dp[0][0]
        return dp2[0]
