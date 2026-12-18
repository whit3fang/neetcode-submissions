class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        l_max, r_max = [0]*n, [0]*n
        cur_max_l, cur_max_r = 0, 0

        for i in range( n):
            l_max[i] = cur_max_l
            r_max[n-1-i] = cur_max_r
            cur_max_l = max(cur_max_l, height[i])
            cur_max_r = max(cur_max_r, height[n-i-1])

        # cur_max = 0
        # for i in range(n-1, -1, -1):
        #     r_max[i] = cur_max
        #     cur_max = max(cur_max, height[i])
        
        # print(height)
        # print(l_max)
        # print(r_max)

        total = 0
        for i, h  in enumerate(height):
            if not r_max[i] or not l_max[i]:
                continue
            
            #print(r_max[i], l_max[i], h)
            min_h = min(r_max[i], l_max[i])
            total += min_h - h if min_h - h > 0 else 0
        
        return total
            
        