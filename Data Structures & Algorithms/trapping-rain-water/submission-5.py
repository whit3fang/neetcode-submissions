class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        #res = [0]*n
        l_max = [0]
        #r_max = []

        best = 0

        for i in range(1, n):
            best = max(best, height[i-1])
            l_max.append(best)
        
        #print(height)
        #print(l_max)

        best = 0
        total = 0
        for i in range(n-2, -1, -1): 
            best = max(best, height[i+1])
            water = min(best, l_max[i]) - height[i]
            #print(i, best, l_max[i], water)
            total += water if water > 0 else 0
            
        
        return total

        