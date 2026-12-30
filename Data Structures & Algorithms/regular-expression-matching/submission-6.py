class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        # Time: O(m * n)
        # Space: O(m, n)
        # dp = defaultdict(bool)
        # m, n = len(s), len(p)
        # def dfs(i, j):
        #     if j == n:
        #         return i == m
        #     if (i, j) in dp:
        #         return dp[(i, j)]
        #     match = i < m and (s[i] == p[j] or p[j] == '.')
        #     if j+1 < n and p[j+1] == '*':
        #         dp[(i, j)] = (match and dfs(i+1, j)) or dfs(i, j+2)
        #         return dp[(i, j)]
        #     if match:
        #         dp[(i, j)] = dfs(i+1, j+1)
        #         return dp[(i, j)]
        #     return dp[(i, j)]
        # return dfs(0, 0)

        m, n = len(s), len(p)
        dp = [[False] * (n+1) for _ in range(m+1)]
        dp[m][n] = True
        for i in range(m, -1, -1):
            for j in range(n-1, -1, -1):
                match = i < m and (s[i] == p[j] or p[j] == '.')
                if j+1 < n and p[j+1] == '*':
                    dp[i][j] = dp[i][j+2]
                    if match:
                        dp[i][j] = dp[i+1][j] or dp[i][j]
                elif match:
                    dp[i][j] = dp[i+1][j+1]
        return dp[0][0]

