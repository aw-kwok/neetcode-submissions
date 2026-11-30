class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()

        res = []

        prev = intervals[0]
        for i in range(1, len(intervals)):
            curr = intervals[i]

            if prev[1] >= curr[0]:
                prev[1] = max(curr[1], prev[1])
                continue
            
            res.append(prev)
            prev = curr
        
        if not res or res[-1] != prev:
            res.append(prev)
        
        return res