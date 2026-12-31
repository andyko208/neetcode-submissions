class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Time: O(n) from iterating through nums
        # Space: O(1)
        maxsum = float('-inf')
        cursum = 0
        for num in nums:
            cursum += num
            if num > cursum:
                cursum = num
            maxsum = max(cursum, maxsum)
        return maxsum