# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return None
        
        prev = slow = fast = head 

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        
        if slow == head:
            print(1)
            return

        prev.next = None
        cur, prev = slow, None

        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp
        
        first, second = head, prev
        
        print(first.val, second.val)
        while first.next and second.next:
            temp1 = first.next
            temp2 = second.next
            first.next = second
            second.next = temp1
            first = temp1
            second = temp2
        
        if not first.next:
            first.next = second
        else:
            second.next = first
        
        
            
            
        