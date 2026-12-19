class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # Time: O(n) from iterating through intervals list
        # Space: O(n) from keeping intervals to append, O(1) auxiliary

        # keep the start and end of the merging intervals
        start, end = newInterval
        res = []
        # iterate through intervals
        for i in range(len(intervals)):
            curStart, curEnd = intervals[i]
            # if one's start smaller than the other's end, merge [min(starts), max(ends)]
            if curStart <= start <= curEnd or start <= curStart <= end:
                start = min(start, curStart)
                end = max(end, curEnd)
            # else, append whichever has smaller start
            else:
                if start <= curStart:
                    res.append([start, end])
                    # if merged is appended, extend the remaining pointers and return res
                    res.extend(intervals[i:])
                    return res
                else:
                    res.append([curStart, curEnd])
        res.append([start, end])
        return res




