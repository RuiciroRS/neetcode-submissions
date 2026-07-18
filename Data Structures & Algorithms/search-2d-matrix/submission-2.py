class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        firstRow, lastRow = 0, len(matrix) - 1
        firstCol, lastCol = 0, len(matrix[0]) -1

        #Finding Row
        while firstRow <= lastRow:
            midRow = (firstRow + lastRow) // 2
            if target >= matrix[midRow][0] and target <= matrix[midRow][-1]:
                break
            elif target >= matrix[midRow][-1]:
                firstRow = midRow + 1
            else:
                lastRow = midRow - 1
        
        if firstRow > lastRow:
            return False
        
        while firstCol <= lastCol:
            midCol =  (firstCol + lastCol) // 2
            if target == matrix[midRow][midCol]:
                return True
            elif target < matrix[midRow][midCol]:
                lastCol = midCol - 1
            else:
                firstCol = midCol + 1
        
        return False

