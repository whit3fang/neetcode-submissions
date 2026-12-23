class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        s = []
        max_area = 0

        for i, h in enumerate(heights):
            last_i = i
            while s and s[-1][1] >= h:
                last_i, last_h = s.pop()
                max_area = max(max_area, last_h * (i - last_i))
            
            s.append((last_i, h))
        
        for i, h in s:
            max_area = max(max_area, h * (len(heights) - i))

        return max_area
            
            
