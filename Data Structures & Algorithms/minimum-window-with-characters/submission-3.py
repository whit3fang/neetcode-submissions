from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countT = Counter(t)
        seen = {}
        has = 0
        need = len(countT)
        res = [-1, -1]
        resLen = float('inf')
        l = 0
        #print(has, need)
        for r, ch in enumerate(s):
            seen[ch] = 1 + seen.get(ch, 0)

            if seen[ch] == countT[ch]:
                has += 1

            while has == need:
                if r - l + 1 < resLen:
                    #print('max -> ', l, r)
                    resLen = r - l + 1
                    res =[l, r]

                seen[s[l]] -= 1
                if s[l] in countT and seen[s[l]] < countT[s[l]]:
                    has -= 1
                l += 1

            #print(l, r, ch, resLen)
            

        l, r = res

        return s[l:r+1] if resLen != float('inf') else ''

      
       
            

            
            
            

        