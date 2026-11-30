class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj_list = [[] for i in range(numCourses)]

        for p in prerequisites:
            adj_list[p[0]].append(p[1])

        visiting = set()
        visited = set()

        def dfs(n):
            if n in visited:
                return True
            if n in visiting:
                return False

            visiting.add(n)

            for neighbor in adj_list[n]:
                if not dfs(neighbor):
                    return False
            
            visiting.remove(n)
            visited.add(n)
        
            return True

        for n in range(len(adj_list)):
            if not dfs(n):
                return False
        
        return True