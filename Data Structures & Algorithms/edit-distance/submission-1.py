class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        dp = {}
        m, n = len(word1), len(word2)
        def dfs(i, j):
            if i == m:
                return n-j
            if j == n:
                return m-i
            if (i, j) in dp:
                return dp[(i, j)]
            skip = 1 + min(dfs(i+1, j), dfs(i, j+1))
            if word1[i] == word2[j]:
                next = dfs(i+1, j+1)
                dp[(i, j)] = min(skip, next)
                return dp[(i, j)]
            else:
                insrep = 1 + dfs(i+1, j+1)
                dp[(i, j)] = min(skip, insrep)
                return dp[(i, j)]
        
        # dfs(0, 0)
        # print(dp)
        return dfs(0, 0)

