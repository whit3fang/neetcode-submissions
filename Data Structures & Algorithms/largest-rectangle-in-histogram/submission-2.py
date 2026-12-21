class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        s = []
        max_area = 0

        for i, h in enumerate(heights):
            last_i = i
            while s and s[-1][1] >= h:
                last_i, last_h = s.pop()
                max_area = max(max_area, (i-last_i)*last_h)
            
            s.append((last_i, h))

        
        #print(s)
        for i, h in s:
            #print()
            max_area = max(max_area, (len(heights)-i)*h)
        
        return max_area