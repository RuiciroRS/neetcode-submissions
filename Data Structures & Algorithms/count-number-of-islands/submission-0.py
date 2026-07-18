class Solution:
    """
    To count number of islands I'll traverse the grid, and go finding ones
    I'll advance as much as possible transforming all 1s into 0s.
    """
    def numIslands(self, grid: List[List[str]]) -> int:
        num_islands = 0
        def traverseIsland(r, c):
            if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]) or grid[r][c] == "0":
                return
            grid[r][c] = "0"

            traverseIsland(r - 1, c)
            traverseIsland(r + 1, c)
            traverseIsland(r, c - 1)
            traverseIsland(r, c + 1)
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    num_islands += 1
                    traverseIsland(i, j)
        
        return num_islands
            
            