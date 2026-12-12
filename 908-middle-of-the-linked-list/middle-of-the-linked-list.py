# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        #init slow and fast to head
        slow = fast = head
        # loop till fast or fast next is None
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        #return slow
        return slow

        