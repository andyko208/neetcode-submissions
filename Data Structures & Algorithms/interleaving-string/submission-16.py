class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)
        dp = defaultdict(bool)
        if m + n != len(s3):
            return False
        def dfs(i, j):
            if i + j == len(s3):
                return True if i == m and j == n else False
            if (i, j) in dp:
                return dp[(i, j)]
            
            if i < m and s1[i] == s3[i+j]:
                if dfs(i+1, j):
                    dp[(i, j)] = True
            if j < n and s2[j] == s3[i+j]:
                if dfs(i, j+1):
                    dp[(i, j)] = True
            return dp[(i, j)]
        return dfs(0, 0)