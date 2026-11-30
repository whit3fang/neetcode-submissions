from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)

        res = []
        for key, value in c.items():
            if len(res) < k:
                heapq.heappush(res, (value, key))
                continue

            if len(res) == k and value > res[0][0]:
                heapq.heappop(res)
                heapq.heappush(res, (value, key))
        
        return [r for _,r in res]