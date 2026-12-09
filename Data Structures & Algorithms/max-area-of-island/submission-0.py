class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        ROWS, COLS = len(grid), len(grid[0])
        directions = [[-1,0], [1,0], [0,-1], [0,1]]
        visited = set()
        area = 0

        def dfs(r, c):
            if(r < 0 or r >= ROWS or c < 0 or c >= COLS or grid[r][c] == 0 or (r,c) in visited):
                return 0

            visited.add((r,c))
            cell_area = 1
            for new_r, new_c in directions:
                cell_area += dfs(new_r + r, new_c + c)
            return cell_area

        for r in range(ROWS):
            for c in range(COLS):
                area = max(area, dfs(r,c))
        
        return area