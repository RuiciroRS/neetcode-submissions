class Solution:
    boxes_positions = [(0,0), (3, 0), (6, 0),
                       (0, 3), (3, 3), (6, 3),
                       (0, 6), (3, 6), (6, 6)]

    def validateRow(self, board, row):
        nums_seen = set()
        for i in range(9):
            curr_num = board[row][i]
            if curr_num == ".":
                    continue
            if curr_num in nums_seen:
                return False
            nums_seen.add(curr_num)
        
        return True
    
    def validateCol(self, board, col):
        nums_seen = set()
        for i in range(9):
            curr_num = board[i][col]
            if curr_num == ".":
                    continue
            if curr_num in nums_seen:
                return False
            nums_seen.add(curr_num)
        
        return True

    def validateBox(self, board, box):
        nums_seen = set()
        row, col = box[0], box[1]
        for i in range(row, row + 3):
            for j in range(col, col + 3):
                curr_num = board[i][j]
                if curr_num == ".":
                    continue
                if curr_num in nums_seen:
                    return False
                nums_seen.add(curr_num)
        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            if not self.validateRow(board, i) or not self.validateCol(board, i) or not self.validateBox(board, self.boxes_positions[i]):
                return False
        return True