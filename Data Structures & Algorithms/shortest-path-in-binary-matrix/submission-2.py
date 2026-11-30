class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        queue = deque([]) # (coords, length of path)
        seen = set()

        directions = [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (1, -1), (-1, -1), (-1, 1)]

        if grid[0][0] == 1:
            return -1

        queue.append(((0, 0), 1))

        while queue:
            coords, path_len = queue.popleft()
            print(queue, coords)

            if coords[0] == len(grid) - 1 and coords[1] == len(grid[0]) - 1:
                return path_len

            seen.add(coords)

            for d in directions:
                r = coords[0] + d[0]
                c = coords[1] + d[1]

                if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]) or grid[r][c] == 1 or (r, c) in seen:
                    continue
                
                queue.append(((r, c), path_len + 1))

        
        return -1