class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        s = []
        best = 0

        for i, h in enumerate(heights):
            last_i = i

            while s and s[-1][0] >= h:
                last_h, last_i = s.pop()
                best = max(best, last_h*(i-last_i))
            
            s.append((h, last_i))

        
        for h, i in s:
            best = max(best, h *(n-i))
        
        return best

            
            
