class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # dp = {}
        # m, n = len(word1), len(word2)
        # def dfs(i, j):
        #     if i == m:
        #         return n-j
        #     if j == n:
        #         return m-i
        #     if (i, j) in dp:
        #         return dp[(i, j)]
        #     skip = 1 + min(dfs(i+1, j), dfs(i, j+1))
        #     if word1[i] == word2[j]:
        #         next = dfs(i+1, j+1)
        #         dp[(i, j)] = min(skip, next)
        #         return dp[(i, j)]
        #     else:
        #         insrep = 1 + dfs(i+1, j+1)
        #         dp[(i, j)] = min(skip, insrep)
        #         return dp[(i, j)]
        # return dfs(0, 0)

        m, n = len(word1), len(word2)
        dp = [[0] * (n+1) for _ in range(m+1)]
        for i in range(m):
            dp[i][n] = m-i
        for j in range(n):
            dp[m][j] = n-j

        for i in range(m-1, -1, -1):
            for j in range(n-1, -1, -1):
                skip = 1 + min(dp[i+1][j], dp[i][j+1])
                if word1[i] == word2[j]:
                    next = dp[i+1][j+1]
                    dp[i][j] = min(skip, next)
                else:
                    insrep = 1 + dp[i+1][j+1]
                    dp[i][j] = min(skip, insrep)
        return dp[0][0]



