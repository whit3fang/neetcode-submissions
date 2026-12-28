class Solution:
    def trap(self, height: List[int]) -> int:
        total = 0
        n = len(height)
        l, r = 0, n - 1
        l_max, r_max = 0, 0
        while l < r:
            l_max = max(l_max, height[l])
            r_max = max(r_max, height[r])

            if l_max < r_max:
                cur = min(l_max, r_max) - height[l]
                l += 1
            else:
                cur = min(l_max, r_max) - height[r]
                r -= 1
                
            if cur <= 0:
                continue
            
            total += cur
    
        return total