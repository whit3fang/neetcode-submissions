class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        s = []
        best = 0
        lo = float('inf')

        for p in prices:
            lo = min(lo, p)
            best = max(best, p - lo)
        return best
