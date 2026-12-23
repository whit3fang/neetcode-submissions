class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        markers = sorted(zip(position, speed))

        stk = []
        for p, s in markers:

            current_t = (target - p)/s

            while stk and (target - stk[-1][0])/stk[-1][1] <= current_t:
                stk.pop()
            
            stk.append((p, s))
        
        return len(stk)


        