from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_map = defaultdict(list)

        for s in strs:
            ana_map[tuple(sorted(s))].append(s)
        
        return list(ana_map.values())
       