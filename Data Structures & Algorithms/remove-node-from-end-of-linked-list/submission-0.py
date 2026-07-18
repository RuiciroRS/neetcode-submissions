# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
        Removing the nth node implies to find the len - n position and do len - n -1 position
        to point to n.next

        2 pointers, start, end. 

        Move end to n in distance
        move both until end keeping prev
        do prev to n.next 
        """
        aux = ListNode(next=head)
        curr = head

        while n > 0:
            curr = curr.next
            n -= 1
        
        left = aux
        while left and curr:
            left = left.next
            curr = curr.next
        
        left.next = left.next.next

        return aux.next