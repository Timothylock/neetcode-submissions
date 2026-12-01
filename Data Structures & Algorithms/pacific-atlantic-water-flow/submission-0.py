class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # Double BFS from both atlantic and pacific, then combine. 
        # Basically, instead of flowing from top to bottom, we ask, can we keep going up? If go down, then no. 
        # Mark all nodes the atlantic can visit that way. 
        # Do the same for pacific

        # Then combine both resultg rids into a final grid that uses AND 

        # Create Grids
        atRes = []
        paRes = []
        for i in range(len(heights)):
            atRes.append([False] * len(heights[0]))
            paRes.append([False] * len(heights[0]))

        # Populate Atlantic initial queue
        queue = []
        for i in range(len(heights) - 1):
            queue.append([i, len(heights[i]) - 1])

        for i in range(len(heights[0])):
            queue.append([len(heights) - 1, i])
        
        atRes = self.bfs(heights, atRes, queue)


        # Populate Pacific initial queue
        queue = []
        for i in range(1, len(heights)):
            queue.append([i, 0])

        for i in range(len(heights[0])):
            queue.append([0, i])

        paRes = self.bfs(heights, paRes, queue)

        print(atRes)
        print(paRes)

        # Combine Both
        res = []
        for y in range(len(heights)):
            for x in range(len(heights[0])):
                if atRes[y][x] and paRes[y][x]:
                    res.append([y,x])
        

        return res

    def bfs(self, origArr, newArr, queue):
        for y, x in queue:
            newArr[y][x] = True

        while len(queue) > 0:
            node = queue.pop(0)
            y, x = node[0], node[1]
            curHeight = origArr[y][x]

            # Up
            if y - 1 >= 0 and origArr[y - 1][x] >= curHeight and newArr[y - 1][x] != True:
                newArr[y-1][x] = True
                queue.append([y-1, x])

            # Down
            if y + 1 < len(origArr) and origArr[y + 1][x] >= curHeight and newArr[y + 1][x] != True:
                newArr[y+1][x] = True
                queue.append([y+1, x])

            # Left
            if x - 1 >= 0 and origArr[y][x - 1] >= curHeight and newArr[y][x - 1] != True:
                newArr[y][x-1] = True
                queue.append([y, x - 1])

            # Right
            if x + 1 < len(origArr[0]) and origArr[y][x + 1] >= curHeight and newArr[y][x + 1] != True:
                newArr[y][x+1] = True
                queue.append([y, x + 1])

        return newArr