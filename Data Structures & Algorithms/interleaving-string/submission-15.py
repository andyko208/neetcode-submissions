class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)
        if m + n != len(s3):
            return False
        # if m < n:
        #     s1, s2 = s2, s1
        #     m, n = n, m
        # dp = [[False] * (n+1) for _ in range(m+1)]
        # dp[m][n] = True
        dp1, dp2 = [False] * (n+1), [False] * (n+1)
        dp1[n] = True
        dp2[n] = True
        for i in range(m, -1, -1):
            for j in range(n, -1, -1):
                if i < m and s1[i] == s3[i+j] and dp2[j]:
                    dp1[j] = dp2[j]
                if j < n and s2[j] == s3[i+j] and dp1[j+1]:
                    dp1[j] = dp1[j+1]
                # if i < m and s1[i] == s3[i+j] and dp[i+1][j]:
                #     dp[i][j] = dp[i+1][j]
                # if j < n and s2[j] == s3[i+j] and dp[i][j+1]:
                #     dp[i][j] = dp[i][j+1]
            dp1, dp2 = [False] * (n+1), dp1
            # dp1[n] = True
            # dp2[n] = True
                # print(dp)
        # return dp[0][0]
        return dp2[0]