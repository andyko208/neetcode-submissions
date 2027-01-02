class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        # dp = defaultdict(bool)
        # m, n = len(s), len(p)
        # def dfs(i, j):
        #     if j == n:
        #         return i == m
        #     if (i, j) in dp:
        #         return dp[(i, j)]
        #     match = i < m and (s[i] == p[j] or p[j] == '.')
        #     if (j + 1) < n and p[j+1] == '*':
        #         dp[(i, j)] = (match and dfs(i+1, j)) or dfs(i, j+2)
        #         return dp[(i, j)]
        #     if match:
        #         dp[(i, j)] = dfs(i+1, j+1)
        #         return dp[(i, j)]
        #     return dp[(i, j)]
        # return dfs(0, 0)
        
        m, n = len(s), len(p)
        dp1, dp2 = [False] * (n+1), [False] * (n+1)
        for i in range(m, -1, -1):
            dp1[n] = i == m
            # print(dp1, dp2)
            for j in range(n-1, -1, -1):
                match = i < m and (s[i] == p[j] or p[j] == '.')
                if (j+1) < n and p[j+1] == '*':
                    dp1[j] = (match and dp2[j]) or dp1[j+2]
                elif match:
                    dp1[j] = dp2[j+1]
            dp1, dp2 = [False] * (n+1), dp1
        return dp2[0]



            