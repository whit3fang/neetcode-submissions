class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        count = {}
        best = 0

        l = 0
        for r in range(n):
            count[s[r]] = 1 + count.get(s[r], 0)

            while count[s[r]] and count[s[r]] > 1:
                count[s[l]] -= 1
                l += 1
            
            best = max(best, r - l + 1)
        
        return best


