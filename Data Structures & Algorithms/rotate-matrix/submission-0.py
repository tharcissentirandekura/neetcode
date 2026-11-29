class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """

        # copy_matrix = copy.deepcopy(matrix)

        # rows = cols = len(matrix[0])
        # for r in range(rows):
        #     for c in range(cols):
        #         matrix[r][c] = copy_matrix[rows-1-c][r]
        # return matrix

        # in-place manipulation

        # 1. reverse cols
        r1 = 0
        r2 = len(matrix) - 1
        n = len(matrix[0])
        j = 0

        while r1 < r2 and j < n:
            while r1 < r2 and j < n:
                matrix[r1][j],matrix[r2][j] = matrix[r2][j],matrix[r1][j]
                r1 += 1
                r2 -= 1
            # reset rows 
            r1 = 0
            r2 = len(matrix) - 1
            # move to the next column
            j += 1
        
        # 2. transpose the matrix
        rows = len(matrix)
        cols = len(matrix[0])
        for r in range(rows):
            # rotate across diagonals
            for c in range(r,cols):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
        

