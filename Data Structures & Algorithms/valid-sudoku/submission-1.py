class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            seen = set()
            for e in row:
                if e == '.':
                    continue

                if int(e) < 1 or int(e) > 9:
                    #print('r 1')
                    return False

                if e in seen:
                    #print('r 2', e, seen)
                    return False
                
                seen.add(e)

        
        
        for i in range(9):
            seen = set()
            for j in range(9):
                e = board[j][i]
                if e == '.':
                    continue
                if int(e) < 1 or int(e) > 9:
                    #print('r 3')
                    return False
                

                if e in seen:
                    #print('r 4')
                    return False
                
                seen.add(e)
        
        
        a = 0

        while a < 9:
            b = 0
            while b < 9:
                seen = set()
                for x in range(a, a+3):
                    for y in range(b, b+3):
                        e = board[x][y]
                        if e == '.':
                            continue
                        if int(e) < 1 or int(e) > 9:
                            print('r 3')
                            return False
                
                        if e in seen:
                            print('r 4')
                            return False
                        seen.add(e)
                b += 3
            a += 3

        # i = 0
        # while i < 9:
        #     for k in range(i, i + 3):
                
        #         j = 0
        #         while j < 9: 
        #             seen = set()
        #             for x in range(j, j + 3):
        #                 e = board[k][x]
        #                 print(k, x, e)
        #                 if e == '.':
        #                     continue
        #                 if int(e) < 1 or int(e) > 9:
        #                     print('r 5')
        #                     return False

        #                 if e in seen:
        #                     print('r 6')
        #                     return False
                
        #                 seen.add(e)
        #             print('_'*10)
        #             j += 3
        #     i+=3
        
        return True
                







