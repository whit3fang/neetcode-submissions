class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        seen = {}
        l = 0
        best = 0
        maxF = 0

        for r in range(len(s)):
            seen[s[r]] = 1 + seen.get(s[r], 0)
            maxF = max(maxF, seen[s[r]])

            while r - l + 1 - maxF > k:
                seen[s[l]] -= 1
                l += 1
            
            best = max(best, r - l + 1)

        return best
            
            



