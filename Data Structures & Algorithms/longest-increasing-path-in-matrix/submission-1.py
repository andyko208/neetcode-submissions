class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        dp = {}
        m, n = len(matrix), len(matrix[0])
        def dfs(i, j, val):
            if not 0 <= i < m or not 0 <= j < n or matrix[i][j] <= val:
                return 0
            if (i, j) in dp:
                return dp[(i, j)]
            res = 1
            # if 0 <= i+1 < m and 0 <= j < n and matrix[i+1][j] > matrix[i][j]:
            res = max(res, 1 + dfs(i+1, j, matrix[i][j]))
            # if 0 <= i-1 < m and 0 <= j < n and matrix[i-1][j] > matrix[i][j]:
            res = max(res, 1 + dfs(i-1, j, matrix[i][j]))
            # if 0 <= i < m and 0 <= j+1 < n and matrix[i][j+1] > matrix[i][j]:
            res = max(res, 1 + dfs(i, j+1, matrix[i][j]))
            # if 0 <= i < m and 0 <= j-1 < n and matrix[i][j-1] > matrix[i][j]:
            res = max(res, 1 + dfs(i, j-1, matrix[i][j]))
            dp[(i, j)] = res
            return dp[(i, j)]
        # print(dp)
        maxPath = 1
        for r in range(m):
            for c in range(n):
                maxPath = max(maxPath, dfs(r, c, -1))
        # print(dp)
        return maxPath