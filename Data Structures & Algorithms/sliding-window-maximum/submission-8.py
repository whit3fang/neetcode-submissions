import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        q = collections.deque()
        res =[]
        l = 0
        for r, n in enumerate(nums):
            #print(l, r, q)
            while q and q[-1][0] < n:
                q.pop()
            
            q.append((n, r))

            if q[0][1] < l:
                q.popleft()
            
            if r - l + 1 == k:
                res.append(q[0][0])
                l += 1
            
        
        return res


            
