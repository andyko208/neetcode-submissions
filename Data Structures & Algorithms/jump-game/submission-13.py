class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # starting from the end, check to see whether taking the max jump reaches the goal
        # if yes, move the goal to it
        # if goal == 0, return True else False
        n = len(nums)
        pos = n-1
        for i in range(n-2, -1, -1):
            if nums[i] + i >= pos:
                pos = i

        return pos == 0
