class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # dp = [[1] * n for _ in range(m)]
        cur = [1] * n
        prev = [1] * n
        for i in range(m-2, -1, -1):
            for j in range(n-2, -1, -1):
                # dp[i][j] = dp[i+1][j] + dp[i][j+1]
                cur[j] = cur[j+1] + prev[j]
            cur, prev = [1] * n, cur
        return prev[0]