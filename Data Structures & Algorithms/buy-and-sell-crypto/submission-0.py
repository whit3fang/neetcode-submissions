class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        s = []
        best = 0
        for p in prices:
            if s:
                if s[-1] < p:
                    best = max(best, p - s[-1])
                    continue
                else:
                    s.pop()
            
            s.append(p)
            
        return best
