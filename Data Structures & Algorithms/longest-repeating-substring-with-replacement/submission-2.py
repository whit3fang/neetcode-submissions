class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        seen = {}
        l = 0
        best = 0
        maxF = 0
        for r, ch in enumerate(s):
            seen[ch] = 1 + seen.get(ch, 0)
            maxF = max(seen[ch], maxF)
            while r - l + 1 - maxF > k:
                seen[s[l]] -= 1
                l += 1
            
            #print(l, r, s[l:r])
            best = max(best, r - l + 1)
        
        return best
 



