from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m = len(s1)
        n = len(s2)

        start, end = 0, m

        c1 = Counter(s1)
        while end <= n:
            c2 = Counter(s2[start:end])

            if c1 == c2:
                return True

            start += 1
            end += 1

        return False

        