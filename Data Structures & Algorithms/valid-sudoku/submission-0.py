class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def validate(lis):
            lis = [i for i in lis if i!='.']
            if len(lis) == len(set(lis)):
                return True
            else:
                return False
        
        board_vertical = [[0 for i in range(9)] for i in range(9)]
        for i in range(9):
            for j in range(9):
                board_vertical[j][i] = board[i][j]

        board_subset = [[] for i in range(9)]
        for i in range(9):
            for j in range(9):
                mi = i//3
                mj = j//3
                if mi == 0 and mj == 0:
                    board_subset[0].append(board[i][j])
                elif mi == 1 and mj == 0:
                    board_subset[1].append(board[i][j])
                elif mi == 2 and mj == 0:
                    board_subset[2].append(board[i][j])
                elif mi == 0 and mj == 1:
                    board_subset[3].append(board[i][j])
                elif mi == 1 and mj == 1:
                    board_subset[4].append(board[i][j])
                elif mi == 2 and mj == 1:
                    board_subset[5].append(board[i][j])
                elif mi == 0 and mj == 2:
                    board_subset[6].append(board[i][j])
                elif mi == 1 and mj == 2:
                    board_subset[7].append(board[i][j])
                elif mi == 2 and mj == 2:
                    board_subset[8].append(board[i][j])

        for i in range(9):
            if not validate(board[i]):
                return False
            if not validate(board_vertical[i]):
                return False
            if not validate(board_subset[i]):
                return False
        
        return True




        
