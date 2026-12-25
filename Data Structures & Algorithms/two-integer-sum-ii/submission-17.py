class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        indMap = {}
        for i, num in enumerate(numbers):
            indMap[num] = i+1
        for i, num in enumerate(numbers):
            key = target - num
            if key in indMap:
                return [i+1, indMap[key]]
        