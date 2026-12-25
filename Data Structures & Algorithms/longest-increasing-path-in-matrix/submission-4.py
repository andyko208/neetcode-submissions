class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m, n = len(matrix), len(matrix[0])
        dp = {}
        def dfs(i, j, prev):
            if not 0 <= i < m or not 0 <= j < n or not matrix[i][j] > prev:
                return 0
            if (i, j) in dp:
                return dp[(i, j)]
            res = 1
            res = max(res, 1 + dfs(i+1, j, matrix[i][j]))
            res = max(res, 1 + dfs(i-1, j, matrix[i][j]))
            res = max(res, 1 + dfs(i, j+1, matrix[i][j]))
            res = max(res, 1 + dfs(i, j-1, matrix[i][j]))
            dp[(i, j)] = res
            return dp[(i, j)]
        for r in range(m):
            for c in range(n):
                dfs(r, c, -1)
        return max(dp.values())