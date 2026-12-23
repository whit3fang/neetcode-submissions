class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = [0]*n

        s = []

        for t in range(n):
            while s and temperatures[s[-1]] < temperatures[t]:
                idx = s.pop()
                res[idx] = t - idx

            s.append(t)


        return res    
            