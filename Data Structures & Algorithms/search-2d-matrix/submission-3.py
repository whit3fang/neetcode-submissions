class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        m, n = len(matrix), len(matrix[0])
        l_m, r_m = 0, m - 1

        def binarySearch(row):
            l_n, r_n = 0, n - 1

            while l_n < r_n:
                mid_x = (l_n + r_n) // 2

                if matrix[row][mid_x] == target:
                    return True

                if matrix[row][mid_x] > target:
                    r_n = mid_x
                else:
                    l_n = mid_x + 1

            return matrix[row][l_n] == target

        # if m == 1:
        #     binarySearch(0)
        #     if n == 1:
        #         return matrix[0][0] == target

        while l_m < r_m:
            mid = (l_m + r_m) // 2

            if matrix[mid][0] == target:
                return True
            

            if matrix[mid][0] < target:
                
                if binarySearch(mid):
                    return True
                l_m = mid + 1
            else:
                r_m = mid
            
        return binarySearch(l_m)



    

