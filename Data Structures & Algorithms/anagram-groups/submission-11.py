from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_map = defaultdict(list)

        for s in strs:
            seen = [0] * 26
            for ch in s:
                seen[ord(ch) - ord('a')] += 1
            
            ana_map[tuple(seen)].append(s)
        
        return list(ana_map.values())
       