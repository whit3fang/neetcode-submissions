from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        count_list = [[] for i in range(len(nums) + 1)]

        c = Counter(nums)

        for key, count in c.items():
            count_list[count].append(key)

        t = 0
        res = []
        #print(count_list)
        for i in range(n, -1, -1):
            #print(i, count_list[i])
            if not count_list[i]:
                continue
            
            for a in count_list[i]:
                t += 1
                res.append(a)

                if t == k:
                    return res
        
        return res
