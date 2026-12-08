class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seenRow = [{} for _ in range(9)]
        seenCol = [{} for _ in range(9)]
        seenGrid = [{} for _ in range(9)]

        for y in range(9):
            for x in range(9):
                num = board[y][x]
                if num in seenRow:
                    return False
                if num in seenCol:
                    return False
                
                print("Grid X Y " +  str(x // 3 * 3 + y // 3))

        return True

        