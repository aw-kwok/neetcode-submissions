class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque([])

        fresh = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    queue.append(((i, j), 0))

        max_len = 0

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while queue:
            coords, path_len = queue.popleft()
            
            for d in directions:
                r = coords[0] + d[0]
                c = coords[1] + d[1]

                if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]) or grid[r][c] != 1:
                    continue
                
                grid[r][c] = 2
                max_len = max(path_len + 1, max_len)
                fresh -= 1

                queue.append(((r, c), path_len + 1))
        
        if fresh > 0:
            return -1
        
        return max_len
