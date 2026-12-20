class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        markers = sorted(zip(position, speed))

        s = []
        for c_p, c_s in markers:
            c_t = (target - c_p)/c_s
            while s and s[-1][1] <= c_t:
                s.pop()
            
            s.append((c_p, (target-c_p)/c_s))
        
        return len(s)
                
            


        