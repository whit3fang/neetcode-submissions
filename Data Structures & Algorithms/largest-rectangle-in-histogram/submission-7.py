class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        s = []
        n = len(heights)
        max_area = 0

        for i, h in enumerate(heights):
            last_i = i
            #print(s, h)
            while s and s[-1][1] >= h:
                last_i, last_h = s.pop()
                max_area = max(max_area, last_h * (i-last_i))
            
            s.append((last_i,h))

        for i, h in s:
            max_area = max(max_area, (n-i)*h)

        return max_area

