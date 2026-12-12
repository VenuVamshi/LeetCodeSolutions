# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        #init slow and fast to head
        slow = fast = head
        #while loop till fast and fast.next is not None
        while fast is not None and fast.next is not None:
            # move slow and fast
            slow = slow.next
            fast = fast.next.next
            #if cycle exist slow is fast 
            if slow is fast:
                return True
        return False