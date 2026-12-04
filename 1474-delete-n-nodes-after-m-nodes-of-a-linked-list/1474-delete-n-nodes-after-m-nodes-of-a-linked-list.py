# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteNodes(self, head: ListNode | None, m: int, n: int) -> ListNode | None:
        sentinal = ListNode(next = head)
        prev = sentinal
        curr = head
        while curr:
            for _ in range(m):
                if curr:
                    prev = curr
                    curr = curr.next

            for _ in range(n):
                if curr:
                    curr = curr.next
            
            prev.next = curr
        return sentinal.next