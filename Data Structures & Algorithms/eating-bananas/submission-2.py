class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        max_pile = max(piles)

        l, r = 1, max_pile

        while l < r :
            mid = (l + r) // 2
            total = 0
            for p in piles:
                total += math.ceil(p/mid)

            #print(mid, total)
            
            if total <= h:
                r = mid
            if total > h:
                l = mid + 1

        return l

        