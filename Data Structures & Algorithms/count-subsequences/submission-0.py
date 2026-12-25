class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp = defaultdict(int)
        def dfs(i, j):
            if i >= len(s):
                return 1 if j == len(t) else 0
            if (i, j) in dp:
                return dp[(i, j)]
            skip = dfs(i+1, j)
            dp[(i, j)] = skip
            if i < len(s) and j < len(t) and s[i] == t[j]:
                take = dfs(i+1, j+1)
                dp[(i, j)] = skip + take
            return dp[(i, j)]
        return dfs(0, 0)
            