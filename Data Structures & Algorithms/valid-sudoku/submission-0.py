class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        #Check Rows


        for i in range(9):
            list1 = []

            for j in range(9):
                if board[i][j] != ".":
                    if board[i][j] in list1:
                        return False
                    list1.append(board[i][j])








        #Check Columns

        for i in range(9):
            list1 = []

            for j in range(9):
                if board[j][i] != ".":
                    if board[j][i] in list1:
                        return False
                    list1.append(board[j][i])





        #Check subboxes

        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                list1 = [board[i][j], board[i][j+1], board[i][j+2], 
                        board[i+1][j], board[i+1][j+1], board[i+1][j+2], 
                        board[i+2][j], board[i+2][j+1], board[i+2][j+2]]
                for item in list1:
                    if list1.count(item) > 1 and item != ".":
                        return False





        return True 
    