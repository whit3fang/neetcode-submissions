class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        l, r = 0, n-1
        best = 0

        while l < r:
            best = max(best, (r-l)*min(heights[l], heights[r]))

            if heights[r] < heights[l]:
                r -= 1
            else:
                l += 1
            
        return best