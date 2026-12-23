class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        total = sum(nums)
        dp = [defaultdict(int) for _ in range(n + 1)]
        dp1, dp2 = defaultdict(int), defaultdict(int)
        # dp[n][target] = 1
        dp1[target], dp2[target] = 1, 1

        for i in range(n-1, -1, -1):
            for s in range(total, -total-1, -1):
                # dp[i][s] = dp[i+1][s + nums[i]] + dp[i+1][s - nums[i]]
                dp1[s] = dp2[s + nums[i]] + dp2[s - nums[i]]
            dp1, dp2 = defaultdict(int), dp1
        # return dp[0][0]
        return dp2[0]