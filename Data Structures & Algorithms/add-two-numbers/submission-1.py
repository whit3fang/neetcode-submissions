# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        res = f = ListNode()
        c = 0
        a, b = l1, l2
        while a and b:
            s = a.val + b.val + c
            n = ListNode(s%10)
            c = 1 if s > 9 else 0
            res.next = n
            a, b, res = a.next, b.next, res.next
        
        r = a or b

        while r:
            s = r.val + c
            n = ListNode(s%10)
            c = 1 if s > 9 else 0
            res.next = n
            res, r = res.next, r.next
        
        if c:
            n = ListNode(c)
            res.next = n
        return f.next

        