class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # starting from the end, check to see whether taking the max jump reaches the goal
        # if yes, move the goal to it
        # if goal == 0, return True else False
        n = len(nums)
        goal = n-1
        for i in range(n-1, -1, -1):
            if nums[i] + i >= goal:
                goal = i
        return True if goal == 0 else False
