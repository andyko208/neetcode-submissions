class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        buckets = [[] for _ in range(n+1)]
        counter = Counter(nums)
        for num, freq in counter.items():
            buckets[freq].append(num)
        topk = []
        for b in buckets[::-1]:
            if b != []:
                topk.extend(b)
            if len(topk) == k:
                break
        return topk

        # {1: 1, 2:2, 3: 3}
        # [[], [1], [2], [3]]
        