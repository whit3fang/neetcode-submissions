import math

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s = []

        for t in tokens:
            #print(t)
            if t.isdigit() or (len(t) > 1 and t[1:].isdigit()):
                s.append(int(t))
            else:
                #print(t, s)
                a = s.pop()
                #print('a ->', a)
                b = s.pop()
                #print('b ->', b)
                c = 0
                if t == '+':
                    c = a + b
                elif t == '-':
                    c = b - a
                elif t == '*':
                    c = a * b
                elif t == '/':
                    c = int(b / a)
                s.append(c)
            
        return s[-1]

        