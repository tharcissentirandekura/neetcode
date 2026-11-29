class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        zero_rows = set()
        zero_cols = set()
        rows = len(matrix)
        cols = len(matrix[0])
        # find all rows and cols with zero in them
        # we can speed up seach by using binary search: O(nlog n)
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    zero_rows.add(r)
                    zero_cols.add(c)
        
        # set the rows and cols to zero
        for r in range(rows):
            for c in range(cols):
                if r in zero_rows or c in zero_cols:
                    matrix[r][c] = 0