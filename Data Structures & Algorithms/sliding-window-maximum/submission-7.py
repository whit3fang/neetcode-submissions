import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        end = k -1
        q = []
        res =[]
        l = 0
        for r, n in enumerate(nums):
            #print(r, l, q, res)
            while q and q[0][1] < l:
                heapq.heappop_max(q)
            #print(q)
            #if not q  or n >= q[0][0]:
            heapq.heappush_max(q, (n, r))
            #print(q)
            if r - l + 1 == k:
                res.append(q[0][0])
                l += 1
        
        return res


            
