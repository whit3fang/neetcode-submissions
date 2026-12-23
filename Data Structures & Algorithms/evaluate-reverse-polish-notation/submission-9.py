import math

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s = []

        for token in tokens:
            if token == '+':
                s.append(s.pop() + s.pop())
            elif token == '-':
                s.append(-s.pop() + s.pop())
            elif token == '*':
                s.append(s.pop() * s.pop())
            elif token == '/':
                n, d = s.pop(), s.pop()
                s.append(int(d/n))
            else:
                s.append(int(token))
        
        return s[-1]

        