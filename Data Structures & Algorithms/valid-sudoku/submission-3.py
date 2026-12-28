#from collections import Set
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowS, colS, gridS = defaultdict(set), defaultdict(set), defaultdict(set)
        
        for m in range(9):
            for n in range(9):
                cell = board[m][n]

                if cell == '.':
                    continue

                if cell in rowS[m] or cell in gridS[(m//3, n//3)] or cell in colS[n]:
                    return False
                
                rowS[m].add(cell)
                colS[n].add(cell)
                gridS[(m//3, n//3)].add(cell)
        
        return True