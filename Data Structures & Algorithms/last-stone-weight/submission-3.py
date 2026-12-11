class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # Time: O(n log n) from calling pop n times
        # Space: O(n) for stones
        maxHeap = [-s for s in stones]
        heapq.heapify(maxHeap)
        while maxHeap:
            x = heapq.heappop(maxHeap)
            if not maxHeap:
                return -x
            y = heapq.heappop(maxHeap)
            diff = -x - -y
            if diff > 0:
                heapq.heappush(maxHeap, -diff)
            # print(maxHeap)
        return 0

        