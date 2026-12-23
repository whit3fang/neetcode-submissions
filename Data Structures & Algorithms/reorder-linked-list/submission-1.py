# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        count = 0
        fast = slow = head
        prev = None
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        
        if slow == head:
            return
        if prev: prev.next = None
        
        print(slow.val)

        def reverse(node):
            cur, prev = node, None

            while cur:
                temp = cur.next
                cur.next = prev
                prev = cur
                cur = temp
            
            return prev

        list1 = head
        slow_copy = slow
        list2 = reverse(slow)
        slow_copy.next = None

        dummy = res = ListNode()
        count = 1
        while list1 and list2:
            if count % 2:
                nxt = list1
                list1 = list1.next
            else:
                nxt = list2
                list2 = list2.next

            res.next = nxt
            res = res.next
            count += 1
        
        res.next = list1 or list2

        head = dummy.next

      