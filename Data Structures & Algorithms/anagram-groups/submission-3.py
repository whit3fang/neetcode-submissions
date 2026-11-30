from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)

        for s in strs:
            c = ''.join(sorted(s))

            seen[c].append(s)   
            
        singles = []
        res = []
        for item in seen.values():
            if len(item) == 1:
                singles.append(item)
            else:
                res.append(item)
        
        if singles:
            res.extend(singles)
        
        return res
        