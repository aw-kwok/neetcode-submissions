class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        # (outdegree, indegree)
        town = [[0, 0] for i in range(0, n + 1)]

        for a, b in trust:
            town[a][0] += 1
            town[b][1] += 1

        for i in range(1, n + 1):
            t = town[i]
            if t[0] == 0 and t[1] == n - 1:
                return i
            
        return -1
