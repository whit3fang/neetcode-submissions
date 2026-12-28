import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = collections.deque()
        # n =  len(nums)

        res = []
        l = 0
        for r, n in enumerate(nums):
            while q and n >= q[-1][0]:
                q.pop()
            
            q.append((n, r))

            if q[0][1] < l:
                q.popleft()
                
            if r - l + 1 == k:
                res.append(q[0][0])
                l += 1   


        return res
            



            
