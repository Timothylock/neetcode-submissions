class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # Find all the islands. Then BFS outwards. Dont include -1s and anything less than current distance
        islands = []
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                if grid[y][x] == 0:
                    islands.append([y, x])

        distance = 0
        queue = islands
        size = len(queue)

        while len(queue) > 0:
            for _ in range(size):
                pos = queue.pop(0)
                y = pos[0]
                x = pos[1]
                grid[y][x] = distance

                # Up
                if y - 1 >= 0 and grid[y-1][x] == 2147483647:
                    grid[y-1][x] = distance + 1
                    queue.append([y-1, x])
                # Down
                if y + 1 < len(grid) and grid[y+1][x] == 2147483647:
                    grid[y+1][x] = distance + 1
                    queue.append([y+1, x])
                # Left
                if x - 1 >= 0 and grid[y][x-1] == 2147483647:
                    grid[y][x-1] = distance + 1
                    queue.append([y, x-1])
                # Right
                if x + 1 < len(grid[y]) and grid[y][x+1] == 2147483647:
                    grid[y][x+1] = distance + 1
                    queue.append([y, x+1])


            size = len(queue)
            distance += 1
            

