class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSum = float('-inf')
        curSum = 0
        for num in nums:
            curSum += num
            if num > curSum:
                curSum = num
            maxSum = max(maxSum, curSum)
        return maxSum
