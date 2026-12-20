class Solution:
    def isValid(self, s: str) -> bool:
        p_map = {
            '}': '{',
            ')': '(',
            ']': '['
        }

        stk = []

        for ch in s:
            if ch not in p_map:
                stk.append(ch)
            else:
                if not stk or stk.pop() != p_map[ch]:
                    return False
        
        return not len(stk)
