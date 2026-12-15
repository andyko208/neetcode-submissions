class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [1] * (n+1)
        one, two = 1, 1
        for i in range(n-2, -1, -1):
            # tmp = one
            # one, two = tmp + two, tmp
            dp[i] = dp[i+1] + dp[i+2]
        return dp[0]
        # return one