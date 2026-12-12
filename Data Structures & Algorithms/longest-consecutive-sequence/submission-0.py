import heapq

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)

        starts = []
        best = 0
        for n in nums:
            if n - 1 not in s and n not in starts:
                starts.append(n)
        
        for start in starts:
            count = 1
            cur = start + 1
            while cur in s:
                count += 1
                cur += 1
            
            best = max(best, count)
        
        return best
