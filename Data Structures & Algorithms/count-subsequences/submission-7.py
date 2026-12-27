class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        # m, n = len(s), len(t)
        # dp = defaultdict(int)
        # def dfs(i, j):
        #     if j == n:
        #         return 1
        #     if i == m:
        #         return 0
        #     if (i, j) in dp:
        #         return dp[(i, j)]
        #     dp[(i, j)] = dfs(i+1, j)
        #     if s[i] == t[j]:
        #         dp[(i, j)] += dfs(i+1, j+1)
        #     return dp[(i, j)]
        # return dfs(0, 0)

        m, n = len(s), len(t)
        # dp = [[0] * (n+1) for _ in range(m+1)]
        dp1, dp2 = [0] * (n+1), [0] * (n+1)
        dp1[n] = 1
        dp2[n] = 1
        # for i in range(m+1):
        #     dp[i][n] = 1
        for i in range(m-1, -1, -1):
            for j in range(n-1, -1, -1):
                # dp[i][j] = dp[i+1][j]
                dp1[j] = dp2[j]
                if s[i] == t[j]:
                    # dp[i][j] += dp[i+1][j+1]
                    dp1[j] += dp2[j+1]
            # print(dp1, dp2)
            dp1, dp2 = [0] * (n+1), dp1
            dp1[n] = 1
        # return dp[0][0]
        return dp2[0]

