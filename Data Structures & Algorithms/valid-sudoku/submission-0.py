class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #eduardo
        # lets begin with every row and column via brute force

        cols = collections.defaultdict(set)
        rows = collections.defaultdict(set) 
        squares = collections.defaultdict(set) #key = (r/3, c/3) rounded 

        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    continue
                if (board[r][c] in rows[r] or 
                    board[r][c] in cols[c] or 
                    board[r][c] in squares[r//3, c//3]): # // is floor division
                        return False
                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                squares[r//3,c//3].add(board[r][c])

        return True
        