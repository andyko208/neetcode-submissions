class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Time: O(m * n) from the 2 for loops
        # Space: O(n)
        cur = [1] * n
        prev = [1] * n
        for i in range(m-2, -1, -1):
            for j in range(n-2, -1, -1):
                cur[j] = cur[j+1] + prev[j]
            cur, prev = [1] * n, cur
        return prev[0]