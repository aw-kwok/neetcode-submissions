class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj_list = [[] for i in range(numCourses)]

        for course, prereq in prerequisites:
            adj_list[course].append(prereq)

        visiting = set()
        visited = set()

        res = []

        def dfs(node):
            if node in visiting:
                return False
            if node in visited:
                return True
            
            visiting.add(node)

            for neighbor in adj_list[node]:
                if not dfs(neighbor):
                    return False

            visiting.remove(node)
            visited.add(node)

            res.append(node)
            return True
        
        for i in range(len(adj_list)):
            if not dfs(i):
                return []
            
        return res