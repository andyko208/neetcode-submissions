class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        dp = [[0] * (n+1) for _ in range(m+1)]
        # for i in range(m):
        #     dp[i][n] = m - i
        # for j in range(n):
        #     dp[m][j] = n - j
        dp1, dp2 = [0] * (n+1), [0] * (n+1)
        for j in range(n):
            dp2[j] = n - j
        for i in range(m-1, -1, -1):
            dp1[n] = m - i
            for j in range(n-1, -1, -1):
                if word1[i] == word2[j]:
                    # dp[i][j] = dp[i+1][j+1]
                    dp1[j] = dp2[j+1]
                else:
                    # dp[i][j] = min(dp[i][j+1], dp[i+1][j], dp[i+1][j+1]) + 1
                    dp1[j] = min(dp1[j+1], dp2[j], dp2[j+1]) + 1
            dp1, dp2 = [0] * (n+1), dp1
        # return dp[0][0]
        return dp2[0]