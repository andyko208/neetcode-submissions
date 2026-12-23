class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        dp = defaultdict(bool)
        def dfs(i, j):
            if i+j == len(s3):
                return True if i == len(s1) and j == len(s2) else False
            if (i, j) in dp:
                return dp[(i, j)]
            

            # dp[(i, j)] = False
            if i < len(s1) and s3[i+j] == s1[i]:
                if dfs(i+1, j):
                    dp[(i, j)] = True
            if j < len(s2) and s3[i+j] == s2[j]:
                if dfs(i, j+1):
                    dp[(i, j)] = True
            return dp[(i, j)]
        return dfs(0, 0)