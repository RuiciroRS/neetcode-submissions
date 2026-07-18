# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        We want to merge the first half with the reversed second half

        Can do it in an array using O(n) space and just an n/2 loop.
        For starters we can have a fast and slow pointers so that we reach the exact half
        Then do the reverse linked list problem on it
        Finally with original pointer to head and to start of second half, do the merge
        """

        # Reach half of the list
        slow, fast = head, head.next
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Reverse second half of linked list
        curr = slow.next
        prev = slow.next = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        # Merge
        first, second = head, prev
        while second:
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
            first, second = temp1, temp2

