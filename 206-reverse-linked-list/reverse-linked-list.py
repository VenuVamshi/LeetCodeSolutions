# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        #init prev and cur 
        prev, cur = None, head
        #loop till cur is not None
        while cur is not None:
            #preserve next unprocessed node
            nextNode = cur.next
            # reverse the current conn.
            cur.next = prev
            #move prev and cur fwd
            prev, cur = cur, nextNode
        #return prev 
        return prev