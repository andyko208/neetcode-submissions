class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        return [tup[0] for tup in sorted(counter.items(), key=lambda x: -x[1])][:k]