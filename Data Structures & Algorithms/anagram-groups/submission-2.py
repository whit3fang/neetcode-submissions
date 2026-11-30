class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}

        for s in strs:
            a = ''.join(sorted(s))

            if a in seen:
                seen[a].append(s)
            else:
                seen[a] = [s]
        
            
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
        