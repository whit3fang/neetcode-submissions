class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s = []
        res = [0] * len(temperatures)

        for i, temp in enumerate(temperatures):
            while s and temp > s[-1][0]:
                _, idx = s.pop()
                res[idx] = i - idx
                
            s.append((temp, i))
        
        return res
        