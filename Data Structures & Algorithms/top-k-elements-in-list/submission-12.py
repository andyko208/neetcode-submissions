class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Time: O(n) from iterating through nums and formulating buckets
        # Space: O(n) from the buckets
        n = len(nums)
        # create buckets to group nums with same freq into
        buckets = [[] for _ in range(n+1)]
        # get the num frequency pair of nums
        counter = Counter(nums)
        
        for num, freq in counter.items():
            buckets[freq].append(num)
        # extend elements in buckets to topk until its filled with k elements
        topk = []
        for b in buckets[::-1]:
            if b != []:
                topk.extend(b)
            if len(topk) == k:
                break
        return topk

        # ex
        # nums = [1, 2, 3], k=3 -> buckets [[], [1], [2], [3]], topk = [1, 2, 3]
        # nums = [1], k=1 -> buckets = [[], [1]], topk = [1]

        