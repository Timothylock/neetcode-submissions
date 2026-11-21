class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # Scan row by row. Once we hit an island, BFS the entire island to 0

        islands = 0
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == "1":
                    islands += 1
                    grid = self.sinkIsland(grid, x, y)

        return islands

    def sinkIsland(self, grid, x, y):

        if x < 0 or x >= len(grid[0]):
            return grid
        if y < 0 or y >= len(grid):
            return grid
        if grid[y][x] == "0":
            return grid

        grid[y][x] = "0"

        grid = self.sinkIsland(grid, x, y - 1)
        grid = self.sinkIsland(grid, x - 1, y)
        grid = self.sinkIsland(grid, x + 1, y)
        grid = self.sinkIsland(grid, x, y + 1)
        return grid