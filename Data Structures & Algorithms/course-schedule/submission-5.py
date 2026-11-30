class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj_list = [[] for i in range(numCourses)]

        for p in prerequisites:
            adj_list[p[0]].append(p[1])

        def dfs(n, visiting, visited):
            if n in visited:
                return True

            visiting.add(n)

            for neighbor in adj_list[n]:
                if neighbor in visiting:
                    return False
                if not dfs(neighbor, visiting, visited):
                    return False
            
            visiting.remove(n)
            visited.add(n)
        
            return True
        
        visiting = set()
        visited = set()

        for n in range(len(adj_list)):
            if not dfs(n, visiting, visited):
                return False
        
        return True