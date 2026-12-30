class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        r = 0
        c = n-1

        '''
        Start from row 0 and column n-1; if value less search in same row. If more jump to next row
        '''
        while r<=m-1 and c>=0:
            val = matrix[r][c]
            if target > val:
                r+=1
            elif target < val:
                c-=1
            else:
                return True
        return False


        