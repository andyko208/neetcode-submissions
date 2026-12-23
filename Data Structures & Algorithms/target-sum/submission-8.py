class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        total = sum(nums)
        dp = [defaultdict(int) for _ in range(n + 1)]
        dp[n][target] = 1

        for i in range(n-1, -1, -1):
            for s in range(total, -total-1, -1):
                dp[i][s] = dp[i+1][s + nums[i]] + dp[i+1][s - nums[i]]
        # print(dp)
        return dp[0][0]