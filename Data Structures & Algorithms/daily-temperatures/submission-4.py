class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s = []
        n = len(temperatures)
        res = [0] * n

        for i in range(n):
            while s and temperatures[i] > temperatures[s[-1]]:
                idx = s.pop()
                res[idx] = i - idx
                
            s.append(i)
        
        return res
        