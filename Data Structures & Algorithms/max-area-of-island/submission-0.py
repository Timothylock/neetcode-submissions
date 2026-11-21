class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        mx = 0
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == 1:
                    grid, size = self.sinkIsland(grid, x, y)
                    mx = max(mx, size)
        
        return mx
        
    # sinIsland returns a grid with the island sunk and the size of the island
    def sinkIsland(self, grid, x, y):
        if x < 0 or x >= len(grid[0]):
            return grid, 0

        if y < 0 or y >= len(grid):
            return grid, 0
        
        if grid[y][x] == 0:
            return grid, 0

        grid[y][x] = 0
        area = 1

        grid, size = self.sinkIsland(grid, x, y - 1)
        area += size
        grid, size = self.sinkIsland(grid, x, y + 1)
        area += size
        grid, size = self.sinkIsland(grid, x - 1, y)
        area += size
        grid, size = self.sinkIsland(grid, x + 1, y)
        area += size

        return grid, area
        