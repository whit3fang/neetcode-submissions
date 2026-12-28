class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        l, r = 0, m -1

        while l < r:
            mid = (l + r) // 2
            #print(l, r, matrix[mid][0])
            if matrix[mid][0] == target:
                return True
            
            if matrix[mid][0] > target:
                r = mid
            else:
                l = mid + 1
        
        row = l - 1 if matrix[l][0] > target else l
        #print(row)
        l, r = 0, n - 1

        while l < r:
            mid = (l + r) // 2

            if matrix[row][mid] == target:
                return True
            
            if matrix[row][mid] > target:
                r = mid
            else:
                l = mid + 1
        
        return matrix[row][l] == target



    

