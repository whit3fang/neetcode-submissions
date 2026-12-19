class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 1:
            return 1
        
        if not len(s):
            return 0

        seen = {}
        start, end = 0, 0
        best = 0

        for i, ch in enumerate(s):
            #print(start, end, ch)
            if ch in seen:
                best = max(best, end - start)
                if seen[ch] >= start:
                    start = seen[ch] + 1
            end += 1
            seen[ch] = i
        
        best = max(best, end - start)

        return best