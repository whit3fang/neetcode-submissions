"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        res = cur = Node(-1)
        nodes = {}
        t = head
        while t:
            n = Node(t.val)
            n.random = t.random
            nodes[t] = n
            cur.next = n
            cur = cur.next
            t = t.next
            
        # for i, k in nodes.items():
        #     print(i.val, k.val)
        cur = res.next
        while cur:
            if cur.random: cur.random = nodes[cur.random]
            cur = cur.next
        
        return res.next