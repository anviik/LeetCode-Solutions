# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteNodes(self, head: ListNode | None, m: int, n: int) -> ListNode | None:
        cur = head
        temp = head
        while cur:
            mv = m
            while cur and mv > 1:
                cur = cur.next
                temp = temp.next
                mv -= 1
            if not cur:
                return head
            temp = cur.next
            mn = n
            while temp and mn > 0: 
                temp = temp.next
                mn -= 1
            cur.next = temp
            cur = temp
        return head
            



        