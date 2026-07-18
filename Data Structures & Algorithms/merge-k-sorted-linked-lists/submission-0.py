# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None
        if len(lists) == 1:
            return lists[0]

        def mergeLists(first, second):
            dummy = ListNode()
            curr = dummy

            while first and second:
                if first.val < second.val:
                    curr.next = first
                    first = first.next
                else:
                    curr.next = second
                    second = second.next
                curr = curr.next
            
            while first:
                curr.next = first
                first = first.next
                curr = curr.next

            while second:
                curr.next = second
                second = second.next
                curr = curr.next
            
            return dummy.next
        
        for i in range(1, len(lists)):
            merged_list = mergeLists(lists[0], lists[i])
            lists[0] = merged_list
        
        return lists[0]
