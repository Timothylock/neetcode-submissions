class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # BFS with all rotten fruit until queue is empty, keep track of turns

        # Find all rotten fruits and add it to queue
        queue = []
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                if grid[y][x] == 2:
                    queue.append([y, x])

        # BFS updating "distance" until theres no more fresh fruits
        distance = -1
        size = len(queue)
        while len(queue) > 0:
            for _ in range(size):
                node = queue.pop(0)
                y, x = node[0], node[1]
                
                # up
                if y - 1 >= 0 and grid[y-1][x] == 1:
                    grid[y-1][x] = 2
                    queue.append([y-1, x])

                # down
                if y + 1 < len(grid) and grid[y+1][x] == 1:
                    grid[y+1][x] = 2
                    queue.append([y+1, x])

                # left
                if x - 1 >= 0 and grid[y][x-1] == 1:
                    grid[y][x-1] = 2
                    queue.append([y, x-1])

                # right
                if x + 1 < len(grid[y]) and grid[y][x+1] == 1:
                    grid[y][x+1] = 2
                    queue.append([y, x+1])

            distance += 1
            size = len(queue)

        distance = max(distance, 0)

        # Scan for remaining fresh fruits
        for row in grid:
            for item in row:
                if item == 1:
                    return -1

        return distance