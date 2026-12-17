from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        h = []
        for key, count in c.items():
            heapq.heappush_max(h, (count, key))

        res = []
        
        for _ in range(k):
            _, key = heapq.heappop_max(h)
            #print(h)
            res.append(key)

        return res