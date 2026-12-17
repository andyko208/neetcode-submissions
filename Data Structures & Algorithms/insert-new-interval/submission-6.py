class Solution:  # Solution class required by NeetCode
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:  # Insert newInterval and merge overlaps
        res = []  # Holds the resulting intervals
        for i in range(len(intervals)):  # Go through each existing interval
            if newInterval[1] < intervals[i][0]:  # New interval ends before current one starts
                res.append(newInterval)  # So place the new interval here
                return res + intervals[i:]  # Remaining intervals are untouched; done
            elif newInterval[0] > intervals[i][1]:  # New interval starts after current one ends
                res.append(intervals[i])  # Current interval comes first, keep it
            else:  # Otherwise the two intervals overlap
                newInterval = [min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]  # Merge them into one
        res.append(newInterval)  # New (possibly merged) interval goes at the end
        return res  # Return the final list