#from collections import Set
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowS = defaultdict(set)
        colS = defaultdict(set)
        gridS = defaultdict(set)

        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val == '.':
                    continue
                
                if val in rowS[i] or val in colS[j] or val in gridS[(i//3,j//3)]:
                    return False
                
                rowS[i].add(val)
                colS[j].add(val)
                gridS[(i//3,j//3)].add(val)

        return True